from source import foo

def test_foo_one():
    assert(foo(1) == "Winner winner chicken dinner!")

def test_foo_two():
    assert(foo(2) == "Close but no cigar")