import ast
from collections import defaultdict

from pyopsee import test_runner
from pyopsee.project_tree import Branch, Function, Module

# Begin code written by Cursor on March 17, 2026
def test_parse_log_line_populates_branches_hit():
    branches_hit = defaultdict(set)

    test_runner.parse_log_line(
        ["tests/test_sample.py", "TestClass", "test_func", "7"], branches_hit
    )

    assert branches_hit["7"] == {"tests/test_sample.py::TestClass::test_func"}


# tmp_path is a pytest fixture which creates a path in the pytest temporary dir
def test_parse_log_file_collects_multiple_entries(tmp_path):
    log_path = tmp_path / "log.csv"
    log_path.write_text(
        "tests/test_a.py,TestA,test_one,testuuid1\n"
        "tests/test_b.py,TestB,test_two,testuuid2\n"
    )

    branches_hit = defaultdict(set)
    test_runner.parse_log_file(str(log_path), branches_hit)

    assert branches_hit["testuuid1"] == {"tests/test_a.py::TestA::test_one"}
    assert branches_hit["testuuid2"] == {"tests/test_b.py::TestB::test_two"}


def test_populate_project_tree_sets_hit_test_names(tmp_path):
    log_path = tmp_path / "log.csv"
    log_path.write_text(
        "tests/test_a.py,TestA,test_one,testuuid1\n"
        "tests/test_b.py,TestB,test_two,testuuid2\n"
    )

    branch1 = Branch(
        branch_id="testuuid1",
        hit_test_names=set(),
        branch_body=[],
        is_implicit_else=False,
        line_to_annotate=1,
    )
    branch2 = Branch(
        branch_id="testuuid2",
        hit_test_names=set(),
        branch_body=[],
        is_implicit_else=False,
        line_to_annotate=2,
    )

    fn = Function(name="f", lineno=0, end_lineno=10, branches=[branch1, branch2])
    module = Module(name="m", functions=[fn], classes=[], root_node=ast.Pass())

    test_runner.populate_project_tree(module, str(log_path))

    assert branch1.hit_test_names == {"tests/test_a.py::TestA::test_one"}
    assert branch2.hit_test_names == {"tests/test_b.py::TestB::test_two"}


def test_read_logs_csv_aggregates_multiple_tests_for_same_branch(tmp_path):
    log_path = tmp_path / "log_same_branch.csv"
    log_path.write_text(
        "tests/test_a.py,TestA,test_one,3\n"
        "tests/test_b.py,TestB,test_two,3\n"
    )

    branches_hit = defaultdict(set)
    test_runner.parse_log_file(str(log_path), branches_hit)

    assert branches_hit["3"] == {
        "tests/test_a.py::TestA::test_one",
        "tests/test_b.py::TestB::test_two",
    }


def test_populate_project_tree_merges_multiple_tests_for_same_branch(tmp_path):
    log_path = tmp_path / "log_same_branch_tree.csv"
    log_path.write_text(
        "tests/test_a.py,TestA,test_one,testuuid1\n"
        "tests/test_b.py,TestB,test_two,testuuid1\n"
    )

    branch = Branch(
        branch_id="testuuid1",
        hit_test_names=set(),
        branch_body=[],
        is_implicit_else=False,
        line_to_annotate=10,
    )

    fn = Function(name="f", lineno=0, end_lineno=10, branches=[branch])
    module = Module(name="m", functions=[fn], classes=[], root_node=ast.Pass())

    test_runner.populate_project_tree(module, str(log_path))

    assert branch.hit_test_names == {
        "tests/test_a.py::TestA::test_one",
        "tests/test_b.py::TestB::test_two",
    }
# End code written by Cursor on March 17, 2026