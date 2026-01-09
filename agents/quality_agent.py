from __future__ import annotations

import json
from typing import Any, Dict

from agents.base_agent import BaseAgent


class QualityAgent(BaseAgent):
    """
    Input: generated code files
    Output: code quality analysis and improvement suggestions
    """

    def analyze_code_quality(self, code_files: Dict[str, str]) -> Dict[str, Any]:
        # Limit code to avoid huge prompts
        sample_files = dict(list(code_files.items())[:3])
        code_pretty = json.dumps(sample_files, indent=2, ensure_ascii=False)

        prompt = f"""
Analyze the quality of this code and provide improvement suggestions.

CODE FILES:
{code_pretty}

Analyze for:
- Code smells (duplication, complexity, long methods)
- Error handling
- Code style and naming conventions
- Missing documentation
- Security issues
- Best practices violations

Return JSON with this schema:
{{
  "quality_score": 0-10,
  "issues": [
    {{
      "severity": "high/medium/low",
      "category": "...",
      "description": "...",
      "suggestion": "..."
    }}
  ],
  "recommendations": ["...", "..."],
  "overall_assessment": "brief summary"
}}
"""
        return self.ask_json(prompt, temperature=0.2)