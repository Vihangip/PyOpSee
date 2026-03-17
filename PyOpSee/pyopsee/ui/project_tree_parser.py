# parse project tree into require data structures

# TODO try without IDs first, then refactor to add them in?
TOP_LEVEL_CLASS_NAME = "Top-Level-Functions"

class ProjectTreeParser:
    tests : list
    test_coverage : dict
    classes : dict
    methods : dict
    branch_totals : dict
    
    def __init__(self, project_tree:dict, tests:list):
        self._generate_test_data(tests)
        self._generate_test_coverage_data(project_tree)
    
    def _generate_test_data(self, tests):
        # entry: {id:"t01", name:"test_name"},
        # TODO waiting for list of tests from Daven
        self.tests = dict()
        return
    
    def _generate_test_coverage_data(self, project_tree): # expecting project_tree as JSON string
        # need to handle top level functions
        # need to handle classes and methods in classes
        if project_tree["functions"]: # there are top level functions
            self.classes[TOP_LEVEL_CLASS_NAME] = 0 # this is counter for num lines in class?
            for function in project_tree["functions"]:
                function_name = function["name"]
                self.methods[(TOP_LEVEL_CLASS_NAME, function_name)] = 0 # counter for num lines in method
                for branch in function["branches"]:
                    branch_id = branch["branch_id"]
                    hit_test_names = branch["hit_test_names"]
                    is_implicit_else = branch["is_implicit_else"]
                    line_to_annotate = branch["line_to_annotate"]
        self.test_coverage
        self.classes
        self.methods
        return 
        '''
          "name": "project_tree.py",
  "functions": [],
  "classes": [
    {
      "name": "Branch",
      "methods": []
    },
    {
      "name": "Function",
      "methods": []
    },
    {
      "name": "Class",
      "methods": []
    },
    {
      "name": "Module",
      "methods": [
        {
          "name": "convert",
          "branches": [
            {
              "branch_id": 0,
              "hit_test_names": [],
              "branch_body": [
                null
              ],
              "is_implicit_else": false,
              "line_to_annotate": 48
            },
            {
              "branch_id": 1,
              "hit_test_names": [],
              "branch_body": [
                null
              ],
              "is_implicit_else": false,
              "line_to_annotate": 49
            },
            {
              "branch_id": 2,
              "hit_test_names": [],
              "branch_body": [
                null
              ],
              "is_implicit_else": false,
              "line_to_annotate": 50
            },
            {
              "branch_id": 3,
              "hit_test_names": [],
              "branch_body": [],
              "is_implicit_else": true,
              "line_to_annotate": 50
            }
          ]
        },
        {
          "name": "to_json_str",
          "branches": []
        }
      ]
    },
    {
      "name": "ProjectTreeVisitor",
      "methods": [
        {
          "name": "__init__",
          "branches": []
        },
        {
          "name": "get_branch_id",
          "branches": []
        },
        {
          "name": "visit_Module",
          "branches": []
        },
        {
          "name": "visit_FunctionDef",
          "branches": [
            {
              "branch_id": 4,
              "hit_test_names": [],
              "branch_body": [
                null
              ],
              "is_implicit_else": false,
              "line_to_annotate": 104
            },
            {
              "branch_id": 5,
              "hit_test_names": [],
              "branch_body": [
                null
              ],
              "is_implicit_else": false,
              "line_to_annotate": 107
            }
          ]
        },
        {
          "name": "visit_ClassDef",
          "branches": []
        },
        {
          "name": "visit_If",
          "branches": [
            {
              "branch_id": 6,
              "hit_test_names": [],
              "branch_body": [
                null,
                null,
                null,
                null
              ],
              "is_implicit_else": false,
              "line_to_annotate": 126
            },
            {
              "branch_id": 7,
              "hit_test_names": [],
              "branch_body": [],
              "is_implicit_else": true,
              "line_to_annotate": 126
            }
          ]
        }
      ]
    }
  ],
  "root_node": null
}
        '''
        '''
        t01: {
            "c01": {
            "m03": {
                branch_hit_lines: {
                5: { is_implicit_else: false,  }, // key is line number
                },
                lines: 7
            },
            all_branch_hit_lines: [5] // aggregate to the class level
            },
        '''
        
    
    # TODO tests meta (test ID to test name)
    def get_tests(self):
        return self.tests

    # TODO test coverage 
    def get_coverage_by_test(self):
        return self.test_coverage

    # TODO branch totals (class/ method ID to total non-trivial method lines)
    def get_total_contained_branches(self):
        return self.branch_totals

    # TODO class and method names (with generated IDs? -> can confirm we need these)
    def get_classes_and_methods(self):
        return self.classes, self.methods
