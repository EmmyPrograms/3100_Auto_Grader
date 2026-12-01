#these are the basic tests that run with every test
#they should include npm run from root
#brainstorm more that would be repetitive

# run/basic_tests.py

import json


def run_basic_tests(repo_path):
    results = {}

    package_path = repo_path / "package.json"

    # Test 1: Check package.json
    if not package_path.is_file():
        results["package_json"] = {
            "passed": False,
            "message": "package.json not found in root directory"
        }
        return results

    results["package_json"] = {
        "passed": True,
        "message": "package.json found"
    }

    # Test 2: Check npm scripts
    try:
        with open(package_path, "r", encoding="utf-8") as file:
            package = json.load(file)

        scripts = package.get("scripts", {})

        valid_scripts = [
            script for script in ("dev", "start")
            if script in scripts
        ]

        results["npm_script"] = {
            "passed": bool(valid_scripts),
            "message": (
                f"Found scripts: {', '.join(valid_scripts)}"
                if valid_scripts
                else "Missing npm run dev or npm run start"
            )
        }

    except (json.JSONDecodeError, OSError) as error:
        results["npm_script"] = {
            "passed": False,
            "message": f"Unable to read package.json: {error}"
        }

    return results