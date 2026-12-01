#connects everything in the "run" folder together
import csv
import json
from datetime import datetime
from urllib.parse import urlparse

from matplotlib.path import Path

from github_clone import clone_repo
from run_tests import run_tests

##checks if it's a github link
def is_indiv(input):
    parsed = urlparse(input)
    return parsed.scheme in ("http", "https") and parsed.hostname == "github.com"

#grades a singular github repo
def grade_repo(github_url, assignment):
    print(f"Grading repository: {github_url} for assignment: {assignment}")
    results = {
        "github_url": github_url,
        "clone_result": {},
        "basic_test_results": {},
        "assignment_test_results": {}
    }
    clone_result = clone_repo(github_url)

    results["clone_result"] = {
        "success": clone_result["success"],
        "message": clone_result["message"]
    }
    #if cloning failed, do not run other tests
    if not clone_result["success"]:
        return results

    try : 
        test_results = run_tests(assignment, clone_result["repo_path"])
        results["basic_test_results"] = test_results["basic"]
        results["assignment_test_results"] = test_results["assignment"]

    except Exception as error:
        results["error"] = str(error)

    #cleans up the temporary directory after tests are run
    finally:
        clone_result["temp_dir"].cleanup()

    return results

#grades from multiple links at once using a csv file
def grade_from_csv(csv_file, assignment):
    print(f"Grading repositories from CSV file: {csv_file} for assignment: {assignment}")
    all_results = {}
    with open(csv_file, mode='r', newline='', encoding='utf-8-sig') as file:
        reader = csv.reader(file)
        for row in reader:
            github_url = row[0]
            result = grade_repo(github_url, assignment)
            all_results[github_url] = result
    return all_results


#saves the results to a json file
def save_results_to_json(results, assignment):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    #generates a filename based on assignment and timestamp (helpful for regrading)
    output_filename = f"results_{assignment}_{timestamp}.json"
    output_path = Path("outputs") / output_filename

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print(f"Results saved to {output_path}")


def main():
    #intake which tests to run 
    github_input = input("Please enter either a github link or the name of a .csv file in the inputs folder: ")
    test = input("Please enter what assignment tests to run: ")

    #run the tests on the cloned repo
    if is_indiv(github_input):
        results = grade_repo(github_input, test)
    else:
        csv_file_path = Path("inputs") / github_input
        results = grade_from_csv(csv_file_path, test)
    #return the log/results of the test
    save_results_to_json(results, test)




if __name__ == "__main__":
    main()