import ast
import json
from ast import AST, NodeVisitor, Pass, If
from dataclasses import dataclass, asdict
from typing import TypedDict, Optional


@dataclass
class Branch:
    # a unique identifier for this Branch
    branch_id: int
    # A set of the names of all tests that cover this branch
    hit_test_names: set[str]
    # `body`/`orelse` branch to which logging should be prepended
    branch_body: list[AST]
    # True iff this Branch represents an 'implied' else case, as part of
    # an if/elif with no else condition.
    # In that case, lineno refers to the final if/elif condition
    is_implicit_else: bool
    # The line of code in the original program to which coverage info
    # should be attached in the report
    line_to_annotate: int


@dataclass
class Function:
    name: str
    lineno: int
    end_lineno: int
    branches: list[Branch]


@dataclass
class Class:
    name: str
    methods: list[Function]


@dataclass
class Module:
    name: str
    functions: list[Function]
    classes: list[Class]
    root_node: AST

    def branches(self):
        for cl in self.classes:
            for fn in cl.methods:
                yield from fn.branches
        for fn in self.functions:
            yield from fn.branches

    # Convert this project tree into a JSON string
    def to_json_str(self):
        # Some types cannot be converted without modification
        def convert(obj):
            if isinstance(obj, set):
                return list(obj)
            elif isinstance(obj, AST):
                return None
            raise TypeError

        return json.dumps(asdict(self), default=convert)


def source_to_project_tree(module_name: str, source_code: str) -> Module:
    visitor = ProjectTreeVisitor(module_name, source_code)
    tree = ast.parse(source_code)
    visitor.visit(tree)
    prune_project_tree(visitor.module)
    return visitor.module


class ProjectTreeVisitor(NodeVisitor):
    # stack frame for visitor
    Frame = TypedDict('Frame',
                      {'class': Optional[Class], 'function': Optional[Function]})

    def __init__(self, module_name: str, source_code: str):
        # init empty Module, to be filled in during traversal
        self.module: Module = Module(name=module_name,
                                     functions=[],
                                     classes=[],
                                     root_node=Pass())
        self.source_lines = source_code.splitlines()
        # pseudo argument stack for the Visitor
        # INVARIANT: len(stack) is the same when entering/exiting a visitor fn
        self.stack: list[ProjectTreeVisitor.Frame] = []
        # unique branch IDs
        self.branch_id: int = -1

    def get_branch_id(self) -> int:
        self.branch_id += 1
        return self.branch_id

    # given an if AST node, scan through the code to find the line
    # number of the "else" label (the ast module doesn't expose this)
    def get_else_line_no(self, if_node: If) -> int:
        # start searching backwards from the `orelse` body
        line_no = if_node.orelse[0].lineno - 2
        while not self.source_lines[line_no].lstrip().startswith('else'):
            line_no -= 1
        return line_no + 1

    def visit_Module(self, node):
        self.module.root_node = node

        # top-level class/function context
        self.stack.append({
            'class': None,
            'function': None
        })
        for stmt in node.body:
            self.visit(stmt)
        self.stack.pop()

    def visit_FunctionDef(self, node):
        new_function = Function(name=node.name,
                                branches=[],
                                lineno=node.lineno,
                                end_lineno=node.end_lineno)

        self.stack.append({
            # no new class context
            'class': self.stack[-1]['class'],
            # new function context
            'function': new_function
        })
        for stmt in node.body:
            self.visit(stmt)
        self.stack.pop()

        if self.stack[-1]['class'] is not None:
            # this is a method
            self.stack[-1]['class'].methods.append(new_function)
        else:
            # this is a top-level function
            self.module.functions.append(new_function)

    def visit_ClassDef(self, node):
        new_class = Class(name=node.name, methods=[])
        self.module.classes.append(new_class)

        self.stack.append({
            # new class context
            'class': new_class,
            # no new function context
            'function': self.stack[-1]['function']
        })
        for stmt in node.body:
            self.visit(stmt)
        self.stack.pop()

    def visit_If(self, node):
        if self.stack[-1]['function'] is not None:
            branches = self.stack[-1]['function'].branches

            # "if" branch
            branches.append(
                Branch(branch_id=self.get_branch_id(),
                       hit_test_names=set(),
                       is_implicit_else=False,
                       branch_body=node.body,
                       line_to_annotate=node.lineno)
            )

            is_elif = (
                    len(node.orelse) == 1 and
                    isinstance(node.orelse[0], If)
            )

            # implicit else
            if len(node.orelse) == 0:
                branches.append(
                    Branch(branch_id=self.get_branch_id(),
                           hit_test_names=set(),
                           is_implicit_else=True,
                           branch_body=node.orelse,
                           line_to_annotate=node.lineno)
                )
            # explicit else, but not an elif
            # (since elif is parsed as else + if, creating a Branch here is redundant)
            elif not is_elif:
                branches.append(
                    Branch(branch_id=self.get_branch_id(),
                           hit_test_names=set(),
                           is_implicit_else=False,
                           branch_body=node.orelse,
                           line_to_annotate=self.get_else_line_no(node))
                )

        for stmt in node.body:
            self.visit(stmt)
        for stmt in node.orelse:
            self.visit(stmt)

    def visit_For(self, node):
        self.visit_loop(node)

    def visit_While(self, node):
        self.visit_loop(node)

    def visit_loop(self, node):
        if self.stack[-1]['function'] is not None:
            self.stack[-1]['function'].branches.append(
                Branch(branch_id=self.get_branch_id(),
                       hit_test_names=set(),
                       is_implicit_else=False,
                       branch_body=node.body,
                       line_to_annotate=node.lineno)
            )
        for stmt in node.body:
            self.visit(stmt)
        for stmt in node.orelse:
            # even though we don't instrument `orelse` on loops, still have to recurse
            self.visit(stmt)


def prune_project_tree(module: Module):
    for c in module.classes:
        # prune methods with no branches
        c.methods = [m for m in c.methods if len(m.branches) > 0]
    # prune classes with no methods (and thus no branches)
    module.classes = [c for c in module.classes if len(c.methods) > 0]
    # prune functions with no branches
    module.functions = [f for f in module.functions if len(f.branches) > 0]
