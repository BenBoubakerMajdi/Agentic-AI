from __future__ import annotations

import subprocess
import os
from typing import Dict, Any


class TestRunner:
    """
    Runs tests and returns results.
    """

    def __init__(self, project_root: str):
        self.project_root = project_root

    def run_pytest(self) -> Dict[str, Any]:
        """
        Run pytest in the generated project.
        Returns test results.
        """
        tests_dir = os.path.join(self.project_root, "tests")
        
        if not os.path.exists(tests_dir):
            return {
                "success": False,
                "error": "No tests directory found",
                "output": ""
            }

        try:
            result = subprocess.run(
                ["pytest", "-v", "--tb=short"],
                cwd=self.project_root,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            return {
                "success": result.returncode == 0,
                "exit_code": result.returncode,
                "output": result.stdout + "\n" + result.stderr,
                "summary": self._extract_summary(result.stdout)
            }
        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": "Tests timed out after 30s",
                "output": ""
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "output": ""
            }

    def _extract_summary(self, output: str) -> str:
        """Extract test summary from pytest output."""
        lines = output.split("\n")
        for line in reversed(lines):
            if "passed" in line or "failed" in line:
                return line.strip()
        return "No summary available"

    def run_coverage(self) -> Dict[str, Any]:
        """
        Run tests with coverage (optional).
        """
        try:
            result = subprocess.run(
                ["pytest", "--cov=app", "--cov-report=term"],
                cwd=self.project_root,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            return {
                "success": result.returncode == 0,
                "output": result.stdout
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }