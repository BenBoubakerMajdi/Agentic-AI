from __future__ import annotations

import os
from typing import Any, Dict, Optional

from memory.project_memory import ProjectMemory
from memory.execution_trace import ExecutionTrace
from tools.git_tool import GitTool
from tools.test_runner import TestRunner
from tools.quality_checker import QualityChecker


class Orchestrator:
    """
    Enhanced Orchestrator that coordinates all agents and tools.
    
    Workflow:
    1. Requirements Agent -> spec
    2. Architecture Agent -> architecture design
    3. Code Agent -> implementation
    4. Test Agent -> tests
    5. Quality Agent -> quality analysis
    6. CI/CD Agent -> pipeline
    7. Run tests and quality checks
    """

    def __init__(
        self,
        requirements_agent,
        architecture_agent,
        code_agent,
        test_agent,
        quality_agent,
        cicd_agent,
        project_root: str,
        enable_git: bool = True,
        enable_quality_checks: bool = True
    ):
        self.requirements_agent = requirements_agent
        self.architecture_agent = architecture_agent
        self.code_agent = code_agent
        self.test_agent = test_agent
        self.quality_agent = quality_agent
        self.cicd_agent = cicd_agent
        
        self.project_root = project_root
        self.generated_root = os.path.join(project_root, "generated")
        
        # Tools
        self.git = GitTool(self.generated_root) if enable_git else None
        self.test_runner = TestRunner(self.generated_root)
        self.quality_checker = QualityChecker(self.generated_root) if enable_quality_checks else None
        
        # Memory & Trace
        self.memory = ProjectMemory()
        self.trace = ExecutionTrace()

    def run(self, user_story: str) -> Dict[str, Any]:
        """
        Execute full workflow from user story to deployed code.
        """
        print("\n" + "="*60)
        print("🚀 AGENTIC AI WORKFLOW STARTING")
        print("="*60)
        
        result = {
            "success": False,
            "user_story": user_story,
            "spec": None,
            "architecture": None,
            "code_written": [],
            "tests_written": [],
            "pipeline_written": [],
            "quality_report": None,
            "test_results": None
        }

        try:
            # STEP 1: Requirements Analysis
            self.trace.start_step("RequirementsAgent", "Analyze user story and generate spec")
            self.memory.add_user_story(user_story)
            
            spec = self.requirements_agent.generate_spec(user_story)
            result["spec"] = spec
            self.memory.add_specification(spec)
            self.trace.end_step("success", f"Generated spec: {spec.get('title', 'N/A')}")

            # STEP 2: Architecture Design
            self.trace.start_step("ArchitectureAgent", "Propose architecture design")
            architecture = self.architecture_agent.propose_architecture(spec)
            result["architecture"] = architecture
            self.memory.set_architecture(architecture)
            self.trace.end_step("success", f"Architecture: {architecture.get('architecture_style', 'N/A')}")

            # STEP 3: Code Generation
            self.trace.start_step("CodeAgent", "Generate code from spec and architecture")
            code_files = self.code_agent.generate_code_files(spec)
            code_written = self.code_agent.save_files(code_files, self.generated_root)
            result["code_written"] = code_written
            self.memory.add_code_version({"files": code_written, "spec_title": spec.get("title")})
            self.trace.end_step("success", f"Generated {len(code_written)} files")

            # STEP 4: Test Generation
            self.trace.start_step("TestAgent", "Generate tests")
            test_files = self.test_agent.generate_tests(spec, code_files)
            tests_written = self.test_agent.save_files(test_files, self.generated_root)
            result["tests_written"] = tests_written
            self.trace.end_step("success", f"Generated {len(tests_written)} test files")

            # STEP 5: CI/CD Pipeline
            self.trace.start_step("CICDAgent", "Generate CI/CD pipeline")
            pipeline_files = self.cicd_agent.generate_pipeline(spec, code_files)
            pipeline_written = self.cicd_agent.save_pipeline(pipeline_files, self.generated_root)
            result["pipeline_written"] = pipeline_written
            self.trace.end_step("success", f"Generated pipeline: {pipeline_written}")

            # STEP 6: Quality Analysis
            if self.quality_checker:
                self.trace.start_step("QualityAgent", "Analyze code quality")
                quality_report = self.quality_agent.analyze_code_quality(code_files)
                result["quality_report"] = quality_report
                self.memory.add_quality_report(quality_report)
                
                score = quality_report.get("quality_score", "N/A")
                self.trace.end_step("success", f"Quality score: {score}/10")

            # STEP 7: Run Tests (if possible)
            self.trace.start_step("TestRunner", "Execute generated tests")
            try:
                test_results = self.test_runner.run_pytest()
                result["test_results"] = test_results
                self.memory.add_test_result(test_results)
                
                status = "success" if test_results.get("success") else "failed"
                self.trace.end_step(status, test_results.get("summary", ""))
            except Exception as e:
                self.trace.end_step("error", f"Test execution failed: {e}")

            # STEP 8: Git Operations (optional)
            if self.git:
                self.trace.start_step("GitTool", "Version control operations")
                self.git.init()
                all_files = code_written + tests_written + pipeline_written
                if all_files:
                    self.git.add(all_files)
                    self.git.commit(f"Generated: {spec.get('title', 'project')}")
                self.trace.end_step("success", f"Committed {len(all_files)} files")

            result["success"] = True
            self.trace.finalize_run("success")

        except Exception as e:
            print(f"\n❌ ERROR in workflow: {e}")
            self.trace.end_step("error", str(e))
            self.trace.finalize_run("failed")
            result["error"] = str(e)

        self._print_summary(result)
        return result

    def _print_summary(self, result: Dict[str, Any]) -> None:
        """Print execution summary."""
        print("\n" + "="*60)
        print("📊 WORKFLOW SUMMARY")
        print("="*60)
        
        if result["spec"]:
            print(f"\n📝 Specification: {result['spec'].get('title', 'N/A')}")
        
        if result["architecture"]:
            print(f"🏗️  Architecture: {result['architecture'].get('architecture_style', 'N/A')}")
        
        if result["code_written"]:
            print(f"\n💻 Code Files Generated ({len(result['code_written'])}):")
            for f in result["code_written"]:
                print(f"   - {f}")
        
        if result["tests_written"]:
            print(f"\n🧪 Test Files Generated ({len(result['tests_written'])}):")
            for f in result["tests_written"]:
                print(f"   - {f}")
        
        if result["quality_report"]:
            qr = result["quality_report"]
            print(f"\n⭐ Quality Score: {qr.get('quality_score', 'N/A')}/10")
            issues = qr.get("issues", [])
            if issues:
                print(f"   Issues found: {len(issues)}")
        
        if result["test_results"]:
            tr = result["test_results"]
            icon = "✅" if tr.get("success") else "❌"
            print(f"\n{icon} Test Results: {tr.get('summary', 'N/A')}")
        
        print("\n" + self.trace.get_summary())
        print("\n" + self.memory.get_summary())
        print("="*60)