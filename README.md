# 3100 AutoGrader

An automated grading tool designed for the **Fall 2026 Software Development course (CSC 3100) at Cal Poly**.


## User Stories

### Grader
- As a grader, I want to grade assignments with less steps, so that the grading process is easier.
- As a grader, I want to provide my students with correct feedback so that they can improve.

### Student
- As a student, I want to be creative without being punished so that I can fully engage with the material.

### Professor
- As a professor, I want to easily change the autograder so that it can stay up to date with the cirriculumn.

## Project Structure

```text
3100_Auto_Grader/
├── assignments/
│   ├── IA<number>/
│   │   ├── IA<number>.rubric.txt
│   │   └── test<number>.py
│   └── ...
│
├── inputs/
│   └── ...
│
├── run/
│   ├── github_clone.py
│   ├── main.py
│   ├── run_tests.py
│   └── url_parser.py
│
└── README.md
```

### Directory Descriptions

| Directory / File | Description |
|---|---|
| `assignments/` | Contains assignment-specific grading rubrics and test cases. |
| `assignments/IA<number>/` | Stores the rubric and tests associated with an individual assignment. |
| `IA<number>.rubric.txt` | Defines the grading criteria for the corresponding assignment. |
| `test<number>.py` | Contains automated tests for evaluating assignment requirements and provides context for the tests. |
| `inputs/` | Stores CSV files containing student identifiers and GitHub repository URLs. |
| `run/` | Contains the core Python scripts responsible for executing the autograder. |
| `github_clone.py` | Handles cloning student GitHub repositories into local temporary directories. |
| `main.py` | Serves as the main entry point for the autograder. |
| `run_tests.py` | Coordinates the execution of both basic and assignment-specific tests. |
| `url_parser.py` | Reads and processes GitHub repository URLs from input files. |


## Development Status

**Status:** In Development

This project is currently being developed to support automated grading of CSC 3100 programming assignments. Features and project structure may change as development progresses.

---

**Last Updated:** November 8, 2026