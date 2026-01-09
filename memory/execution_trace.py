from __future__ import annotations

import json
import os
from datetime import datetime
from typing import Any, Dict, List


class ExecutionTrace:
    """
    Logs execution flow: which agents were called, what they produced, timing.
    """

    def __init__(self, trace_file: str = "memory/execution_trace.json"):
        self.trace_file = trace_file
        self.current_run: Dict[str, Any] = {
            "run_id": datetime.now().strftime("%Y%m%d_%H%M%S"),
            "start_time": datetime.now().isoformat(),
            "steps": []
        }
        self.all_runs: List[Dict[str, Any]] = []
        self.load()

    def load(self) -> None:
        """Load previous traces."""
        if os.path.exists(self.trace_file):
            try:
                with open(self.trace_file, "r", encoding="utf-8") as f:
                    self.all_runs = json.load(f)
                print(f"📋 Loaded {len(self.all_runs)} previous execution traces")
            except Exception as e:
                print(f"⚠️  Could not load traces: {e}")

    def save(self) -> None:
        """Save all traces."""
        try:
            os.makedirs(os.path.dirname(self.trace_file), exist_ok=True)
            with open(self.trace_file, "w", encoding="utf-8") as f:
                json.dump(self.all_runs, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"⚠️  Could not save traces: {e}")

    def start_step(self, agent_name: str, task: str) -> None:
        """Log start of an agent step."""
        step = {
            "step_number": len(self.current_run["steps"]) + 1,
            "agent": agent_name,
            "task": task,
            "start_time": datetime.now().isoformat(),
            "status": "running"
        }
        self.current_run["steps"].append(step)
        print(f"\n🔄 STEP {step['step_number']}: {agent_name} - {task}")

    def end_step(self, status: str = "success", output_summary: str = "") -> None:
        """Log end of current step."""
        if self.current_run["steps"]:
            step = self.current_run["steps"][-1]
            step["end_time"] = datetime.now().isoformat()
            step["status"] = status
            step["output_summary"] = output_summary
            
            icon = "✅" if status == "success" else "❌"
            print(f"{icon} {step['agent']} completed: {status}")

    def finalize_run(self, final_status: str = "success") -> None:
        """Finalize and save current run."""
        self.current_run["end_time"] = datetime.now().isoformat()
        self.current_run["status"] = final_status
        self.all_runs.append(self.current_run)
        self.save()
        print(f"\n📊 Execution trace saved: {self.current_run['run_id']}")

    def get_summary(self) -> str:
        """Get summary of current run."""
        total_steps = len(self.current_run["steps"])
        successful = sum(1 for s in self.current_run["steps"] if s.get("status") == "success")
        
        summary = f"""
📊 EXECUTION TRACE
==================
Run ID: {self.current_run['run_id']}
Total Steps: {total_steps}
Successful: {successful}/{total_steps}
"""
        for step in self.current_run["steps"]:
            icon = "✅" if step.get("status") == "success" else "❌"
            summary += f"\n{icon} {step['step_number']}. {step['agent']}: {step['task']}"
        
        return summary