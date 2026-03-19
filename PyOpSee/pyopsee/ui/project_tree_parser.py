from dataclasses import dataclass
import json
from pyopsee.project_tree import Module, Function

TOP_LEVEL_CLASS_NAME = "Top-Level-Functions"

@dataclass
class ParsedObject:
    size: int
    num_branches: int

# TODO try without IDs first, then refactor to add them in?
class ProjectTreeParser:
    @staticmethod
    def generate_project_tree_data(project_tree: Module, test_names: list) -> tuple[list, dict, dict, dict]:
        tests = ProjectTreeParser._generate_test_data(test_names)
        test_coverage, classes, functions = ProjectTreeParser._generate_test_coverage_data(project_tree)
        return tests, test_coverage, classes, functions
    
    @staticmethod
    def _generate_test_data(test_names: list) -> dict:
        tests = list()
        for test_name in test_names:
            [file_name, class_name, func_name] = test_name.split("::")
            tests.append({"name": func_name, "class": class_name, "file": file_name})
        return tests
    
    @staticmethod
    def _parse_function_coverage(class_name, function: Function, test_coverage: dict[str, dict], classes: dict[str, ParsedObject], functions: dict[str, ParsedObject]):
        function_name = function.name
        function_lines = function.end_lineno-function.lineno + 1
        functions[f"{class_name}.{function.name}"] = ParsedObject(function_lines, len(function.branches))
        classes[class_name].size += function_lines
        classes[class_name].num_branches += len(function.branches)

        for branch in function.branches:
            hit_test_names = branch.hit_test_names
            is_implicit_else = branch.is_implicit_else
            line_to_annotate = branch.line_to_annotate
            for test in hit_test_names:
                test_coverage.setdefault(test, dict())
                test_coverage[test].setdefault(class_name, dict())
                test_coverage[test][class_name].setdefault(function_name, dict())
                test_coverage[test][class_name].setdefault("all_branch_hit_lines", list())
                test_coverage[test][class_name][function_name].setdefault("branch_hit_lines", dict())
                test_coverage[test][class_name][function_name].setdefault("lines", function_lines)
                test_coverage[test][class_name][function_name]["branch_hit_lines"][line_to_annotate] = { "is_implicit_else": is_implicit_else}
                test_coverage[test][class_name]["all_branch_hit_lines"].append(line_to_annotate)
        return 

    @staticmethod
    def _generate_test_coverage_data(project_tree: Module) -> dict:
        classes = dict()
        functions = dict()
        test_coverage = dict()
        if project_tree.functions: # there are top level functions
            classes[TOP_LEVEL_CLASS_NAME] = ParsedObject(0, 0)
            for function in project_tree.functions:
                ProjectTreeParser._parse_function_coverage(TOP_LEVEL_CLASS_NAME, function, test_coverage, classes, functions)
        
        for entry in project_tree.classes:
            class_name = entry.name
            classes[class_name] = ParsedObject(0,0)
            for function in entry.methods:
                ProjectTreeParser._parse_function_coverage(class_name, function, test_coverage, classes, functions)

        return test_coverage, classes, functions