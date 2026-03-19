from pyopsee.project_tree import *
from pyopsee.ui.project_tree_parser import *



def test_one_branch_covered():
    if_elif_else = """def foo():
    if baz:
        # baz
        pass
    elif bar:
        # comment
        pass
    else:
        # this is a comment
        pass
    """
    tree = source_to_project_tree('if_elif_else', if_elif_else)
    tree.functions[0].branches[0].hit_test_names=['fake']
    parser = ProjectTreeParser.generate_project_tree_data(tree, ["fakemodule::fakeclass::fakeName"])
    assert 'fake' in parser.get_coverage_by_test()
    assert 'Top-Level-Functions' in parser.get_classes()
    assert "Top-Level-Functions.foo" in parser.get_functions()
    assert 'Top-Level-Functions' in parser.get_coverage_by_test()['fake']
    assert 'foo' in parser.get_coverage_by_test()['fake']['Top-Level-Functions']
    assert parser.get_coverage_by_test()['fake']['Top-Level-Functions']['foo']['lines'] == 10
