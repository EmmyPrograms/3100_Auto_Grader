import unittest
from run.github_clone import clone_repo

class TestCloneRepo(unittest.TestCase):
    def test_clone_valid_repo(self):
        # Test cloning a valid repository (my own)
        github_url = "https://github.com/EmmyPrograms/csc-308-app.git"

        result = clone_repo(github_url)

        try : 
            self.assertTrue(result["repo_path"].is_dir())
            self.assertTrue((result["repo_path"] / '.git').exists())
            self.assertTrue((result["repo_path"] / "package.json").is_file())
        finally:
            result["temp_dir"].cleanup()

if __name__ == "__main__":
    unittest.main()