from __future__ import annotations

import json
from typing import Any, Dict

from agents.base_agent import BaseAgent


class ArchitectureAgent(BaseAgent):
    """
    Input: spec JSON
    Output: architecture design (layers, patterns, components)
    """

    def propose_architecture(self, spec: Dict[str, Any]) -> Dict[str, Any]:
        spec_pretty = json.dumps(spec, indent=2, ensure_ascii=False)

        prompt = f"""
Based on this specification, propose a software architecture.

SPEC:
{spec_pretty}

Provide an architecture design with:
- Architecture style (layered, microservices, hexagonal, etc.)
- Main layers/components and their responsibilities
- Recommended design patterns
- Rationale for choices

Return JSON with this schema:
{{
  "architecture_style": "...",
  "layers": [
    {{
      "name": "...",
      "components": ["..."],
      "responsibilities": ["..."]
    }}
  ],
  "patterns": ["Repository Pattern", "Dependency Injection", ...],
  "rationale": "why this architecture fits the requirements",
  "diagram_text": "optional ASCII or mermaid-style diagram"
}}

Keep it simple and appropriate for the spec size.
"""
        return self.ask_json(prompt, temperature=0.3)