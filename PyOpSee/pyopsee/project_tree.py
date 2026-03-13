import json
from ast import AST, NodeVisitor, Pass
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
    # In that case, lineno refers to the body of the if condition
    is_implicit_else: bool
    # The line of code in the original program to which coverage info
    # should be attached in the report
    line_to_annotate: int


@dataclass
class Function:
    name: str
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


class ProjectTreeVisitor(NodeVisitor):
    # stack frame for visitor
    Frame = TypedDict('Frame',
                      {'class': Optional[Class], 'function': Optional[Function]})

    def __init__(self, module_name):
        # init empty Module, to be filled in during traversal
        self.module: Module = Module(name=module_name,
                                     functions=[],
                                     classes=[],
                                     root_node=Pass())
        # pseudo argument stack for the Visitor
        # INVARIANT: len(stack) is the same when entering/exiting a visitor fn
        self.stack: list[ProjectTreeVisitor.Frame] = []
        # unique branch IDs
        self.branch_id: int = -1

    def get_branch_id(self) -> int:
        self.branch_id += 1
        return self.branch_id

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
        new_function = Function(name=node.name, branches=[])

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
            # Create branch for "if" case
            first_body_line = node.body[0].lineno
            self.stack[-1]['function'].branches.append(
                Branch(branch_id=self.get_branch_id(),
                       hit_test_names=set(),
                       is_implicit_else=False,
                       branch_body=node.body,
                       line_to_annotate=first_body_line))
            # Create branch for "else" case
            is_implicit = len(node.orelse) == 0
            self.stack[-1]['function'].branches.append(
                Branch(branch_id=self.get_branch_id(),
                       hit_test_names=set(),
                       is_implicit_else=is_implicit,
                       branch_body=node.orelse,
                       line_to_annotate=first_body_line if is_implicit else node.orelse[0].lineno))
        for stmt in node.body:
            self.visit(stmt)
        for stmt in node.orelse:
            self.visit(stmt)
