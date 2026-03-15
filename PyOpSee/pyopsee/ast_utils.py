from ast import AST, parse, unparse

def to_ast(file_path: str) -> AST:
    r = open(file_path,'r')
    return parse(r.read())

def from_ast(tree: AST) -> str:
    return unparse(tree)