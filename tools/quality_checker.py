from __future__ import annotations

import subprocess
import os
from typing import Dict, Any, List


class QualityChecker:
    """
    Runs code quality tools (flake8, black, etc.).
    """

    def __init__(self, project_root: str):
        self.project_root = project_root

    def run_flake8(self, target_dir: str = "app") -> Dict[str, Any]:
        """
        Run flake8 linter.
        """
        target_path = os.path.join(self.project_root, target_dir)
        
        if not os.path.exists(target_path):
            return {
                "success": True,
                "issues": [],
                "message": f"Directory {target_dir} not found, skipping flake8"
            }

        try:
            result = subprocess.run(
                ["flake8", target_path, "--max-line-length=120"],
                cwd=self.project_root,
                capture_output=True,
                text=True,
                timeout=20
            )
            
            issues = []
            if result.stdout:
                for line in result.stdout.strip().split("\n"):
                    if line:
                        issues.append(line)
            
            return {
                "success": result.returncode == 0,
                "issues": issues,
                "count": len(issues)
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def run_black_check(self, target_dir: str = "app") -> Dict[str, Any]:
        """
        Check code formatting with black.
        """
        target_path = os.path.join(self.project_root, target_dir)
        
        if not os.path.exists(target_path):
            return {
                "success": True,
                "message": f"Directory {target_dir} not found, skipping black"
            }

        try:
            result = subprocess.run(
                ["black", "--check", target_path],
                cwd=self.project_root,
                capture_output=True,
                text=True,
                timeout=20
            )
            
            return {
                "success": result.returncode == 0,
                "formatted": result.returncode == 0,
                "output": result.stdout if result.stdout else "All files formatted correctly"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def format_with_black(self, target_dir: str = "app") -> Dict[str, Any]:
        """
        Auto-format code with black.
        """
        target_path = os.path.join(self.project_root, target_dir)
        
        try:
            result = subprocess.run(
                ["black", target_path],
                cwd=self.project_root,
                capture_output=True,
                text=True,
                timeout=20
            )
            
            return {
                "success": True,
                "output": result.stdout
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def check_all(self) -> Dict[str, Any]:
        """
        Run all quality checks.
        """
        results = {
            "flake8": self.run_flake8(),
            "black": self.run_black_check()
        }
        
        all_passed = all(r.get("success", False) for r in results.values())
        
        return {
            "all_passed": all_passed,
            "checks": results
        }