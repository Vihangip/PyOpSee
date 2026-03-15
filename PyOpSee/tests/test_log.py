from pyopsee.injected_code import *
import ast

# def test_injected_code():
#     print_ast("./output/test_log.txt", 1)


# def test_loop():
#     code_str = """
# for i in range(1,10):
#     print(i)
# """
#     tree = ast.parse(code_str)
#     print(ast.dump(tree, indent=2))


# toy to test a double import of os works (it does)
def test_double_import():
    i = 0
    if i == 0:
        import os
        running_test = os.environ.get('PYTEST_CURRENT_TEST')
        print(running_test.split('::')[0] + ',' + running_test.split('::')[-1].split(' (')[0] + ',' + f'{i}' + '\n')
    elif i == 0:
        import os
        running_test = os.environ.get('PYTEST_CURRENT_TEST')
        print(running_test.split('::')[0] + ',' + running_test.split('::')[-1].split(' (')[0] + ',' + f'{i}' + '\n')
    
    if i == 0:
        import os
        running_test = os.environ.get('PYTEST_CURRENT_TEST')
        print(running_test.split('::')[0] + ',' + running_test.split('::')[-1].split(' (')[0] + ',' + f'{i}' + '\n')


# TODO: Add tests that the log statements are properly created and added to the AST, both to the individual branch's list and the entire AST (root in Module)