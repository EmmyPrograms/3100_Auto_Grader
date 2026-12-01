#this code will clone a github repository temporarily 
#also will report error to be logged later if clone fails within a dictionary
import subprocess
import tempfile
from pathlib import Path

def clone_repo(github_url: str):
    temp_dir = tempfile.TemporaryDirectory()
    repo_path = Path(temp_dir.name) / "submission"

    try:
        result = subprocess.run(
            ["git", "clone", "--depth", "1", github_url, str(repo_path)],
            check=True,
            capture_output=True,
            text=True,
            timeout=60
        )

        return {
            "success": True,
            "temp_dir": temp_dir,
            "repo_path": repo_path,
            "message": "Repository cloned successfully"
        }

    except subprocess.CalledProcessError as error:
        temp_dir.cleanup()

        return {
            "success": False,
            "temp_dir": None,
            "repo_path": None,
            "message": error.stderr.strip()
        }

    except subprocess.TimeoutExpired:
        temp_dir.cleanup()

        return {
            "success": False,
            "temp_dir": None,
            "repo_path": None,
            "message": "Repository cloning timed out after 60 seconds"
        }

    except OSError as error:
        temp_dir.cleanup()

        return {
            "success": False,
            "temp_dir": None,
            "repo_path": None,
            "message": str(error)
        }
