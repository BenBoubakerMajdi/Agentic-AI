from __future__ import annotations

import json
import os
from typing import Any, Dict, List

from agents.base_agent import BaseAgent


class CICDAgent(BaseAgent):
    """
    Input: spec + code files
    Output: CI/CD pipeline configuration (GitHub Actions, GitLab CI, etc.)
    """

    def generate_pipeline(self, spec: Dict[str, Any], code_files: Dict[str, str]) -> Dict[str, str]:
        tech = spec.get("tech_choice", {})
        framework = tech.get("framework", "fastapi")
        test_framework = tech.get("test_framework", "pytest")

        prompt = f"""
Generate a CI/CD pipeline configuration for this project.

TECH STACK:
- Framework: {framework}
- Test framework: {test_framework}
- Language: {tech.get("language", "python")}

Requirements:
- Run on push and pull requests
- Install dependencies
- Run tests
- Run linting (optional)
- Use GitHub Actions format

Return JSON with this schema:
{{
  "pipeline_file": ".github/workflows/ci.yml",
  "content": "the full YAML content as a string"
}}

Keep it simple and functional.
"""
        data = self.ask_json(prompt, temperature=0.2)
        return {data.get("pipeline_file", ".github/workflows/ci.yml"): data.get("content", "")}

    def save_pipeline(self, pipeline_files: Dict[str, str], root_dir: str) -> List[str]:
        written: List[str] = []
        for rel_path, content in pipeline_files.items():
            abs_path = os.path.join(root_dir, rel_path)
            os.makedirs(os.path.dirname(abs_path), exist_ok=True)
            with open(abs_path, "w", encoding="utf-8") as fp:
                fp.write(content)
            written.append(rel_path)
        return written