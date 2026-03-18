# This file will have our CLI, and is run when our module is run from the terminal
# e.g. `python -m pyopsee`
print("PyOpSee")

"""
LOG_FILE_PATH = output/log_${uuid}.csv
code_file = args[1]
test_file = args[2]

# Ron:
code_text = read(code_file)
code_ast = to_ast(code_text)
ast_with_else = mod_ast(code_ast)
project_tree = create_project_tree(ast_with_else) # project_tree contains branchIds and AST nodes

# Ofek
injected_ast = inject(project_tree, LOG_FILE_PATH) # likely directly modifies ast_with_else to add log statements

# Daven
injected_code = unast(injected_ast)
run_tests(test_file, injected_code)
populated_tree = populate_tree(project_tree, LOG_FILE_PATH)
tree_json = json_serialize(populated_tree)
write_to_file(tree_json)

# Vihangi/Erica:
visualize(TREE_JSON_FILE_PATH)
"""
