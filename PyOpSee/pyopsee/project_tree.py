from ast import AST
from dataclasses import dataclass


@dataclass
class Block:
    # A set of the names of all tests that cover this line
    hit_test_names: set[str]
    # AST node before which to insert instrumentation for this block
    log_node: AST
    # True iff this Block represents an "implied" else case, as part of
    # an if/elif with no else condition.
    # In that case, lineno and end_lineno refer to the if/elif block.
    is_implicit_else: bool
    # First line of block (1-indexed)
    lineno: int
    # Last line of block (??? indexed) TODO(ron) figure out indexing
    end_lineno: int


@dataclass
class Function:
    name: str
    blocks: list[Block]


@dataclass
class Class:
    name: str
    methods: list[Function]


@dataclass
class Module:
    name: str
    functions: list[Function]
    classes: list[Class]

# TODO(ron) module must insert a `pass` into empty `orelse` nodes, to use as `log_insertion_node`
