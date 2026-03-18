import json
from ast import AST
from dataclasses import dataclass, asdict


@dataclass
class Branch:
    # a unique identifier for this Branch
    branch_id: int
    # A set of the names of all tests that cover this branch
    hit_test_names: set[str]
    # AST node before which to insert instrumentation for this branch
    log_node: AST
    # True iff this Branch represents an "implied" else case, as part of
    # an if/elif with no else condition.
    # In that case, lineno refers to the body of the if condition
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

# TODO(ron) module must insert a `pass` into empty `orelse` nodes, to use as `log_insertion_node`
