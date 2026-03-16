from pyopsee.injected_code import *
import ast
from pyopsee.log import *

TEST_LOG_PATH = "./tests/test_log.csv"

# TODO: Add tests that the log statements are properly created and added to the AST, both to the individual branch's list and the entire AST (root in Module)

def test_single_branch():
    original_code = """
def foo(x):
    if x == 0:
        return 0
    elif x == 1:
        return 1
    else:
        return 2
"""
    injected_code = """
def foo(x):
    if x == 0:
    import os
    running_test = os.environ.get('PYTEST_CURRENT_TEST')
    with open(f"{TEST_LOG_PATH}", 'a') as f:
        f.write(running_test.split('::')[0] + ',' + running_test.split('::')[-1].split(' (')[0] + ',' + f'{0}' + '\\n')
        return 0
    elif x == 1:
    import os
    running_test = os.environ.get('PYTEST_CURRENT_TEST')
    with open(f"{TEST_LOG_PATH}", 'a') as f:
        f.write(running_test.split('::')[0] + ',' + running_test.split('::')[-1].split(' (')[0] + ',' + f'{1}' + '\\n')
        return 1
    else:
    import os
    running_test = os.environ.get('PYTEST_CURRENT_TEST')
    with open(f"{TEST_LOG_PATH}", 'a') as f:
        f.write(running_test.split('::')[0] + ',' + running_test.split('::')[-1].split(' (')[0] + ',' + f'{2}' + '\\n')
        return 2
"""
    # TODO: convert to ProjectTree; take AST or code?
    root = ast.parse(original_code) 
    expected = ast.parse(injected_code)
    project_tree = None
    add_logs(project_tree, TEST_LOG_PATH)
    assert (root == expected)
    assert(project_tree.root_node == expected)
    