from pyopsee.project_tree import *
import ast


def test_three_case_if():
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
    res = source_to_project_tree('if_elif_else', if_elif_else)

    assert res.name == 'if_elif_else'
    assert len(res.functions) == 1
    assert len(res.classes) == 0
    assert isinstance(res.root_node, ast.Module)

    fn = res.functions[0]
    assert fn.name == 'foo'
    assert len(fn.branches) == 3
    assert fn.lineno == 1
    assert fn.end_lineno == 13

    [b1, b2, b3] = fn.branches
    assert b1.branch_id != b2.branch_id and b2.branch_id != b3.branch_id
    assert b1.line_to_annotate == 2
    assert b2.line_to_annotate == 6
    assert b3.line_to_annotate == 10
    assert not (b1.is_implicit_else or b2.is_implicit_else or b3.is_implicit_else)


def test_if_elif():
    if_elif = """def zib():
    print("blah blah blah")
    if baz:
        # baz
        pass
    elif bar:
        # comment
        pass
    """
    res = source_to_project_tree('if_elif', if_elif)

    assert res.name == 'if_elif'
    assert len(res.functions) == 1
    assert len(res.classes) == 0
    assert isinstance(res.root_node, ast.Module)

    fn = res.functions[0]
    assert fn.name == 'zib'
    assert len(fn.branches) == 3
    assert fn.lineno == 1
    assert fn.end_lineno == 8

    [b1, b2, b3] = fn.branches
    assert b1.branch_id != b2.branch_id and b2.branch_id != b3.branch_id
    assert b1.line_to_annotate == 3
    assert b2.line_to_annotate == 6
    assert b3.line_to_annotate == 6
    assert not (b1.is_implicit_else or b2.is_implicit_else)
    assert b3.is_implicit_else


def test_fns_in_class():
    in_class = """class Spigot():
    volume: int = 3.1415
    def flush():
        if True:
            explode(self)
    def clean():
        print("cleaning")
        if ...:
            print("done")
        else:
            print("uh oh!")
    def simple():
        pass
    """
    res = source_to_project_tree('fns_in_class', in_class)

    assert res.name == 'fns_in_class'
    assert len(res.functions) == 0
    assert len(res.classes) == 1
    assert isinstance(res.root_node, ast.Module)

    cls = res.classes[0]
    assert cls.name == 'Spigot'
    assert len(cls.methods) == 2
    [m1, m2] = cls.methods

    assert m1.name == 'flush'
    assert len(m1.branches) == 2
    [b1, b2] = m1.branches
    assert not b1.is_implicit_else
    assert b2.is_implicit_else
    assert b1.line_to_annotate == b2.line_to_annotate == 4

    assert m2.name == 'clean'
    assert len(m2.branches) == 2
    [b1, b2] = m2.branches
    assert not (b1.is_implicit_else or b2.is_implicit_else)
    assert b1.line_to_annotate == 8
    assert b2.line_to_annotate == 10


def test_loops():
    loops = """def test(a: str, b: str, im):
    for x in im:
        for y in x:
            for z in y:
                do_something(x, y, z)
    while condition():
        do_something_else()
        if a == b:
            print("equal")
        else:
            print("unequal") 
    """
    res = source_to_project_tree('loops', loops)

    assert res.name == 'loops'
    assert len(res.functions) == 1
    assert len(res.classes) == 0
    assert isinstance(res.root_node, ast.Module)

    fn = res.functions[0]
    assert fn.name == 'test'
    assert len(fn.branches) == 6

    [b1, b2, b3, b4, b5, b6] = fn.branches
    assert b1.line_to_annotate == 2
    assert b2.line_to_annotate == 3
    assert b3.line_to_annotate == 4
    assert b4.line_to_annotate == 6
    assert b5.line_to_annotate == 8
    assert b6.line_to_annotate == 10


def test_prune_empty():
    empty = """class Spigot():
    volume: int = 3.1415
    def flush():
        explode(self)
    def clean():
        print("cleaning")
        print("done")
def no_branches():
    print("this has no branches")
    """
    res = source_to_project_tree('empty', empty)

    assert len(res.functions) == 0
    assert len(res.classes) == 0
