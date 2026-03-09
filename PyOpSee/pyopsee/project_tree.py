from ast import AST
from dataclasses import dataclass


@dataclass
class Block:
    # A set of the names of all tests that cover this line
    hit_test_names: set[str]
    # AST node before which to insert instrumentation for this block
    log_node: AST
    # First line of block (1-indexed) TODO(ron) what if block doesn't exist in client code?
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
