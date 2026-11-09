#this code will clone a github repository temporarily 


import subprocess
import tempfile
from pathlib import Path

def clone_repo(github_url: str):
    temp_dir = tempfile.TemporaryDirectory()
    repo_path = Path(temp_dir.name) / "submission"

    subprocess.run(
        ["git", "clone", "--depth", "1", github_url, str(repo_path)],
        check=True,
        capture_output=True,
        text=True,
        timeout=60
    )

    return temp_dir, repo_path
