from __future__ import annotations

import json
import os
from datetime import datetime
from typing import Any, Dict, List, Optional


class ProjectMemory:
    """
    Stores project context, decisions, and history.
    Simple JSON-based persistence.
    """

    def __init__(self, memory_file: str = "memory/project_memory.json"):
        self.memory_file = memory_file
        self.data: Dict[str, Any] = {
            "project_info": {},
            "decisions": [],
            "user_stories": [],
            "specifications": [],
            "architecture": {},
            "code_versions": [],
            "test_results": [],
            "quality_reports": []
        }
        self.load()

    def load(self) -> None:
        """Load memory from file if exists."""
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, "r", encoding="utf-8") as f:
                    self.data = json.load(f)
                print(f"📚 Loaded memory from {self.memory_file}")
            except Exception as e:
                print(f"⚠️  Could not load memory: {e}")

    def save(self) -> None:
        """Save memory to file."""
        try:
            os.makedirs(os.path.dirname(self.memory_file), exist_ok=True)
            with open(self.memory_file, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
            print(f"💾 Saved memory to {self.memory_file}")
        except Exception as e:
            print(f"⚠️  Could not save memory: {e}")

    def add_user_story(self, story: str) -> None:
        """Record a user story."""
        self.data["user_stories"].append({
            "timestamp": datetime.now().isoformat(),
            "story": story
        })
        self.save()

    def add_specification(self, spec: Dict[str, Any]) -> None:
        """Record a specification."""
        self.data["specifications"].append({
            "timestamp": datetime.now().isoformat(),
            "spec": spec
        })
        self.save()

    def set_architecture(self, architecture: Dict[str, Any]) -> None:
        """Record architecture decision."""
        self.data["architecture"] = {
            "timestamp": datetime.now().isoformat(),
            "design": architecture
        }
        self.save()

    def add_decision(self, decision: str, rationale: str) -> None:
        """Record a technical decision."""
        self.data["decisions"].append({
            "timestamp": datetime.now().isoformat(),
            "decision": decision,
            "rationale": rationale
        })
        self.save()

    def add_code_version(self, version_info: Dict[str, Any]) -> None:
        """Record code generation."""
        self.data["code_versions"].append({
            "timestamp": datetime.now().isoformat(),
            **version_info
        })
        self.save()

    def add_test_result(self, result: Dict[str, Any]) -> None:
        """Record test execution result."""
        self.data["test_results"].append({
            "timestamp": datetime.now().isoformat(),
            **result
        })
        self.save()

    def add_quality_report(self, report: Dict[str, Any]) -> None:
        """Record quality analysis."""
        self.data["quality_reports"].append({
            "timestamp": datetime.now().isoformat(),
            **report
        })
        self.save()

    def get_last_specification(self) -> Optional[Dict[str, Any]]:
        """Get most recent specification."""
        if self.data["specifications"]:
            return self.data["specifications"][-1]["spec"]
        return None

    def get_architecture(self) -> Optional[Dict[str, Any]]:
        """Get current architecture."""
        if self.data["architecture"]:
            return self.data["architecture"].get("design")
        return None

    def get_summary(self) -> str:
        """Get memory summary."""
        return f"""
📚 PROJECT MEMORY SUMMARY
========================
User Stories: {len(self.data['user_stories'])}
Specifications: {len(self.data['specifications'])}
Decisions: {len(self.data['decisions'])}
Code Versions: {len(self.data['code_versions'])}
Test Runs: {len(self.data['test_results'])}
Quality Reports: {len(self.data['quality_reports'])}
Architecture Defined: {'Yes' if self.data['architecture'] else 'No'}
"""