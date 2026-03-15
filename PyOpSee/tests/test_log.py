from pyopsee.injected_code import *
import ast

def test_injected_code():
    print_ast("./output/test_log.txt", 1)


def test_loop():
    code_str = """
for i in range(1,10):
    print(i)
"""
    tree = ast.parse(code_str)
    print(ast.dump(tree, indent=2))