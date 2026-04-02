import ast
from pyopsee.project_tree import *
from pyopsee.log import *

TEST_LOG_PATH = "./tests/test_log.csv"

def test_top_level_function():
    original_code = """
def foo(x):
    if x == 0:
        return 0
    elif x == 1:
        return 1
    else:
        return 2
"""
    project_tree = source_to_project_tree("test", original_code)
    branch_ids = [br.branch_id for br in project_tree.branches()]

    injected_code = f"""
def foo(x):
    if x == 0:
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[0]}' + '\\n')
        return 0
    elif x == 1:
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[1]}' + '\\n')
        return 1
    else:
        
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[2]}' + '\\n')
        return 2
"""
    expected = ast.parse(injected_code)
    add_logs(project_tree, TEST_LOG_PATH)
    # assert (ast.unparse(project_tree.root_node) == ast.unparse(expected)) # commented out because it won't always be reliable
    assert (ast.dump(project_tree.root_node, indent=2, annotate_fields=True, include_attributes=False) 
            == ast.dump(expected, indent=2, annotate_fields=True, include_attributes=False))
    
def test_class_method():
    original_code = """
class MyClass():
    def foo(x):
        if x == 0:
            return 0
        elif x == 1:
            return 1
        else:
            return 2
"""
    project_tree = source_to_project_tree("test", original_code)
    branch_ids = [br.branch_id for br in project_tree.branches()]

    injected_code = f"""
class MyClass():
    def foo(x):
        if x == 0:
            running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
            if running_test is not None:
                running_test = running_test.split('::')
                with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                    fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[0]}' + '\\n')
            return 0
        elif x == 1:
            running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
            if running_test is not None:
                running_test = running_test.split('::')
                with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                    fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[1]}' + '\\n')
            return 1
        else:
            running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
            if running_test is not None:
                running_test = running_test.split('::')
                with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                    fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[2]}' + '\\n')
            return 2
"""
    expected = ast.parse(injected_code)
    add_logs(project_tree, TEST_LOG_PATH)
    # assert (ast.unparse(project_tree.root_node) == ast.unparse(expected)) # commented out because it won't always be reliable
    assert (ast.dump(project_tree.root_node, indent=2, annotate_fields=True, include_attributes=False) 
            == ast.dump(expected, indent=2, annotate_fields=True, include_attributes=False))

# Also includes two implicit else cases
def test_class_and_top_level():
    original_code = """
class MyClass():
    def foo(x):
        if x == 0:
            return 0
        elif x == 1:
            return 1
        else:
            return 2 

def bar():
    y = 12
    if y > 4 and y != 10:
        print('gotcha!')
        return y + 2
    if y == 12:
        print('surprise!')
        y = y - 2
    elif y == 23:
        print('a different branch')
        return y + 5
"""
    project_tree = source_to_project_tree("test", original_code)
    branch_ids = [br.branch_id for br in project_tree.branches()]

    injected_code = f"""
class MyClass():
    def foo(x):
        if x == 0:            
            running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
            if running_test is not None:
                running_test = running_test.split('::')
                with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                    fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[0]}' + '\\n')
            return 0
        elif x == 1:            
            running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
            if running_test is not None:
                running_test = running_test.split('::')
                with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                    fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[1]}' + '\\n')
            return 1
        else:            
            running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
            if running_test is not None:
                running_test = running_test.split('::')
                with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                    fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[2]}' + '\\n')
            return 2

def bar():
    y = 12
    if y > 4 and y != 10:       
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[3]}' + '\\n')
        print('gotcha!')
        return y + 2
    else:       
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[4]}' + '\\n')
        
    if y == 12:       
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[5]}' + '\\n')
        print('surprise!')
        y = y - 2
    elif y == 23:       
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[6]}' + '\\n')
        print('a different branch')
        return y + 5
    else:        
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[7]}' + '\\n')
   
"""
    expected = ast.parse(injected_code)
    add_logs(project_tree, TEST_LOG_PATH)
    # assert (ast.unparse(project_tree.root_node) == ast.unparse(expected)) # commented out because it won't always be reliable
    assert (ast.dump(project_tree.root_node, indent=2, annotate_fields=True, include_attributes=False) 
            == ast.dump(expected, indent=2, annotate_fields=True, include_attributes=False))

def test_nested_if():
    original_code = """
def foo(x):
    if x == 0:
        if callFunction() == 'hello':
            print('this function exists')
    elif x == 1:
        y = someOtherFunction(x)
        if y < 12 or y >= 18:
            print('you are approved!')
        else:
            print('you are NOT allowed!')
        return 1
    else:
        return 2
"""
    project_tree = source_to_project_tree("test", original_code)
    branch_ids = [br.branch_id for br in project_tree.branches()]

    injected_code = f"""
def foo(x):
    if x == 0:        
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[0]}' + '\\n')
        
        if callFunction() == 'hello':           
            running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
            if running_test is not None:
                running_test = running_test.split('::')
                with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                    fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[1]}' + '\\n')
            print('this function exists')
        else:            
            running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
            if running_test is not None:
                running_test = running_test.split('::')
                with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                    fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[2]}' + '\\n')
    elif x == 1:        
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[3]}' + '\\n')
        y = someOtherFunction(x)
        if y < 12 or y >= 18:            
            running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
            if running_test is not None:
                running_test = running_test.split('::')
                with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                    fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[5]}' + '\\n')
            print('you are approved!')
        else:            
            running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
            if running_test is not None:
                running_test = running_test.split('::')
                with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                    fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[6]}' + '\\n')
            print('you are NOT allowed!')
        return 1
    else:       
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[4]}' + '\\n')
        return 2
"""
    expected = ast.parse(injected_code)
    add_logs(project_tree, TEST_LOG_PATH)
    # assert (ast.unparse(project_tree.root_node) == ast.unparse(expected)) # commented out because it won't always be reliable
    assert (ast.dump(project_tree.root_node, indent=2, annotate_fields=True, include_attributes=False) 
            == ast.dump(expected, indent=2, annotate_fields=True, include_attributes=False))
    
def test_loop():
    original_code = """
def foo(x):
    for i in range(0, x):
        print(i)
    
    while x < 10:
        if x > 5:
            print("bah")
        x = x + 2
"""
    project_tree = source_to_project_tree("test", original_code)
    branch_ids = [br.branch_id for br in project_tree.branches()]

    injected_code = f"""
def foo(x):
    for i in range(0, x):        
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[0]}' + '\\n')
        print(i)
    
    while x < 10:        
        running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
        if running_test is not None:
            running_test = running_test.split('::')
            with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[1]}' + '\\n')
        if x > 5:            
            running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
            if running_test is not None:
                running_test = running_test.split('::')
                with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                    fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[2]}' + '\\n')
            print("bah")
        else:
            running_test = __import__('os').environ.get('PYTEST_CURRENT_TEST')
            if running_test is not None:
                running_test = running_test.split('::')
                with open('{TEST_LOG_PATH}', 'a', encoding='utf-8') as fi:
                    fi.write(running_test[0] + '|' + running_test[1].split(' (')[0] + '|' + running_test[-1].split(' (')[0] + '|' + '{branch_ids[3]}' + '\\n')
        x = x + 2
"""
    expected = ast.parse(injected_code)
    add_logs(project_tree, TEST_LOG_PATH)
    # assert (ast.unparse(project_tree.root_node) == ast.unparse(expected)) # commented out because it won't always be reliable
    assert (ast.dump(project_tree.root_node, indent=2, annotate_fields=True, include_attributes=False) 
            == ast.dump(expected, indent=2, annotate_fields=True, include_attributes=False))
    
def test_no_branches():
    original_code = """
def foo(x):
    y = x + 1
    return doSomethingElse(y, x)
"""
    injected_code = f"""
def foo(x):
    y = x + 1
    return doSomethingElse(y, x)
"""
    expected = ast.parse(injected_code)
    project_tree = source_to_project_tree("test", original_code)
    add_logs(project_tree, TEST_LOG_PATH)
    # assert (ast.unparse(project_tree.root_node) == ast.unparse(expected)) # commented out because it won't always be reliable
    assert (ast.dump(project_tree.root_node, indent=2, annotate_fields=True, include_attributes=False) 
            == ast.dump(expected, indent=2, annotate_fields=True, include_attributes=False))
    