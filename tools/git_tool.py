from __future__ import annotations

import os
import subprocess
from typing import List, Optional


class GitTool:
    """
    Simple Git operations wrapper.
    For TP purposes, we'll simulate Git operations.
    """

    def __init__(self, repo_path: str):
        self.repo_path = repo_path

    def init(self) -> bool:
        """Initialize git repo if not exists."""
        try:
            git_dir = os.path.join(self.repo_path, ".git")
            if not os.path.exists(git_dir):
                subprocess.run(["git", "init"], cwd=self.repo_path, check=True, capture_output=True)
                print(f"✅ Git initialized in {self.repo_path}")
                return True
            return True
        except Exception as e:
            print(f"⚠️  Git init failed: {e}")
            return False

    def add(self, files: List[str]) -> bool:
        """Stage files."""
        try:
            subprocess.run(["git", "add"] + files, cwd=self.repo_path, check=True, capture_output=True)
            print(f"✅ Staged {len(files)} files")
            return True
        except Exception as e:
            print(f"⚠️  Git add failed: {e}")
            return False

    def commit(self, message: str) -> bool:
        """Commit staged files."""
        try:
            subprocess.run(
                ["git", "commit", "-m", message],
                cwd=self.repo_path,
                check=True,
                capture_output=True
            )
            print(f"✅ Committed: {message}")
            return True
        except Exception as e:
            print(f"⚠️  Git commit failed: {e}")
            return False

    def status(self) -> str:
        """Get git status."""
        try:
            result = subprocess.run(
                ["git", "status", "--short"],
                cwd=self.repo_path,
                check=True,
                capture_output=True,
                text=True
            )
            return result.stdout
        except Exception as e:
            return f"Error: {e}"

    def log_summary(self, n: int = 5) -> str:
        """Get last n commits."""
        try:
            result = subprocess.run(
                ["git", "log", f"-{n}", "--oneline"],
                cwd=self.repo_path,
                check=True,
                capture_output=True,
                text=True
            )
            return result.stdout
        except Exception:
            return "No commits yet"