from pyopsee.log import add_logs
from pyopsee import test_runner
from pyopsee.constants import DEMO_PROJECT_NAME
from pyopsee.project_tree import source_to_project_tree

# Begin code written by Cursor on March 17, 2026
def test_run_tests_with_modified_ast_writes_expected_csv(tmp_path, monkeypatch):
    # all of these are dummy paths and are used in the test runner to avoid using real paths
    repo_root = tmp_path / "repo"
    demo_project_dir = repo_root / DEMO_PROJECT_NAME
    source_file_name = "source_under_test.py"
    test_file_name = "test_source_under_test.py"
    log_path = tmp_path / "test_analysis.csv"
    tmp_dir = tmp_path / ".tmp"

    # in reality, this is retrieved directly from the demo project's source code to pass into source_to_project_tree()
    source_code = """
def foo(x):
    if x == 0:
        return 1
    return 2
"""
    # create the project tree from the source code
    project_tree = source_to_project_tree("source_under_test", source_code)
    expected_branch_id = str(next(project_tree.branches()).branch_id)
    
    # inject the logs into the project tree
    add_logs(project_tree, str(log_path))
    modified_ast = project_tree.root_node

    test_code = """
from source_under_test import foo


def test_logs_branch_hit():
    assert foo(0) == 1
def test_logs_branch_not_hit():
    assert foo(1) == 2
"""
    # create the demo project directory to copy the test file from
    demo_project_dir.mkdir(parents=True)
    (demo_project_dir / test_file_name).write_text(test_code)

    # monkeypatch the test runner to use the correct dummy constants for this test (to avoid using real paths)
    monkeypatch.setattr(test_runner, "REPO_ROOT", str(repo_root), raising=False)
    monkeypatch.setattr(test_runner, "TMP_DIR", str(tmp_dir), raising=False)

    # run the tests against the injected source code to create CSV
    test_runner.run_tests(modified_ast, source_file_name, test_file_name)

    assert log_path.exists()
    rows = [line.strip() for line in log_path.read_text().splitlines() if line.strip()]
    assert len(rows) == 2
    csv_columns = rows[0].split(",")
    assert len(csv_columns) == 4
    assert csv_columns[0].endswith(test_file_name)
    assert csv_columns[1] == "test_logs_branch_hit"
    assert csv_columns[2] == "test_logs_branch_hit"
    assert csv_columns[3] == expected_branch_id

# End code written by Cursor on March 17, 2026
