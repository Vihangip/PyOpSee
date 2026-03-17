from pyopsee.project_tree import *
import ast

# function to traverse the project_tree
def add_logs(project_tree_root: Module, log_file_path: str):
    # loop over classes
    for cl in project_tree_root.classes:
        for fn in cl.methods:
            for br in fn.branches:
                add_log(br, log_file_path)
    
    # loop over top-level functions
    for fn in project_tree_root.functions:
        for br in fn.branches:
            add_log(br, log_file_path)
    
    ast.fix_missing_locations(project_tree_root.root_node)

# add an individual log statement to an AST node in this branch
def add_log(branch: Branch, log_file_path: str):
    # logs are of the form: test_method_name,(test_class_name | test_file_name),test_file_name,branch_id
    code_str = f"""
import os
running_test = os.environ.get('PYTEST_CURRENT_TEST').split('::')
with open('{log_file_path}', 'a') as fi:
    fi.write(running_test[0] + ',' + running_test[1].split(' (')[0] + ',' + running_test[-1].split(' (')[0] + ',' + '{branch.branch_id}' + '\\n')
    """
    nodes = ast.parse(code_str).body
    # loop in reverse order over the nodes to add, adding each one to the head of the branch_body list
    for i in range(len(nodes) - 1, -1, -1):
        branch.branch_body.insert(0, nodes[i])
    
    
