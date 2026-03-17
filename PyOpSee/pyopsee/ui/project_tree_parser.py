import json

TOP_LEVEL_CLASS_NAME = "Top-Level-Functions"

# TODO try without IDs first, then refactor to add them in?
# TODO removed branch totals and put with classes and functions - need to make sure it makes sense

class ProjectTreeParser:
    tests : list
    test_coverage : dict
    classes : dict
    functions : dict
    
    # ASSUMPTION: project_tree is json str version of the tree
    def __init__(self, project_tree:str, test_names:list):
        self.classes = dict()
        self.functions = dict()
        self._generate_test_data(test_names)
        self._generate_test_coverage_data(json.loads(project_tree))
    
    def _generate_test_data(self, test_names):
        # TODO figure out if we want to parse these further
        self.tests = test_names
        return
    
    def _parse_function_coverage(self, class_name, function):
        function_name = function["name"]
        function_start = function["lineno"]
        function_end = function["end_lineno"]
        function_lines = function_end-function_start # TODO confirm end - start will give right num lines
        self.functions[(class_name, function_name)] = {"size": function_lines, "num_branches": len(function["branches"])}
        self.classes[class_name]["size"] += function_lines
        self.classes[class_name]["num_branches"] += len(function["branches"])

        for branch in function["branches"]:
            hit_test_names = branch["hit_test_names"]
            is_implicit_else = branch["is_implicit_else"]
            line_to_annotate = branch["line_to_annotate"]
            for test in hit_test_names:
                self.test_coverage.setdefault(test, dict())
                self.test_coverage[test].setdefault(class_name, dict())
                self.test_coverage[test][class_name].setdefault(function_name, dict())
                self.test_coverage[test][class_name].setdefault("all_branch_hit_lines", list())
                self.test_coverage[test][class_name][function_name].setdefault("branch_hit_lines", dict())
                self.test_coverage[test][class_name][function_name].setdefault("lines", function_lines)
                self.test_coverage[test][class_name][function_name]["branch_hit_lines"][line_to_annotate] = { "is_implicit_else": is_implicit_else}
                self.test_coverage[test][class_name]["all_branch_hit_lines"].append(line_to_annotate)
    
    def _generate_test_coverage_data(self, project_tree): # expecting project_tree as JSON string
        if project_tree["functions"]: # there are top level functions
            self.classes[TOP_LEVEL_CLASS_NAME] = {"size": 0, "num_branches": 0}
            for function in project_tree["functions"]:
                self._parse_function_coverage(TOP_LEVEL_CLASS_NAME, function)
        
        for entry in project_tree["classes"]:
            class_name = entry["name"]
            self.classes[class_name] = {"size": 0, "num_branches": 0}
            for function in entry["methods"]:
                self._parse_function_coverage(class_name, function)
                    
    def get_tests(self):
        return self.tests

    def get_coverage_by_test(self):
        return self.test_coverage

    def get_classes(self):
        return self.classes

    def get_functions(self):
        return self.functions
