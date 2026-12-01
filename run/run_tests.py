#Runs both basic tests and assignment specific tests
#Returns results as a dictionary (main will convert to json and write to file)

import importlib

from .basic_tests import run_basic_tests


def run_tests(assignment, repo_path):
    results = {
        "basic": {},
        "assignment": {}
    }

    # Run basic tests
    try:
        print(f"Running basic tests on {repo_path}...")
        results["basic"] = run_basic_tests(repo_path)

    except Exception as error:
        results["basic"]["error"] = {
            "passed": False,
            "message": str(error)
        }

    # Run assignment tests
    try:
        print(f"Running assignment tests for {assignment} on {repo_path}...")
        #need for the file path
        module = importlib.import_module(
            f"assignments.{assignment}.test"
        )

        results["assignment"] = module.run_test(repo_path)

    except Exception as error:
        results["assignment"]["error"] = {
            "passed": False,
            "message": str(error)
        }

    return results
