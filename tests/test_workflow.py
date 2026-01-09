"""
Tests for the Agentic AI workflow.
"""

import os
import sys
import pytest
from unittest.mock import Mock, patch

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.base_agent import OpenAICompatibleClient, LLMConfig
from agents.requirements_agent import RequirementsAgent
from agents.architecture_agent import ArchitectureAgent
from agents.code_agent import CodeAgent
from agents.test_agent import TestAgent
from agents.quality_agent import QualityAgent
from agents.cicd_agent import CICDAgent
from agents.orchestrator import Orchestrator


@pytest.fixture
def mock_client():
    """Create a mock LLM client."""
    cfg = LLMConfig(
        base_url="http://mock",
        api_key="mock-key",
        model="mock-model"
    )
    return OpenAICompatibleClient(cfg)


@pytest.fixture
def test_agents(mock_client, tmp_path):
    """Create test agents."""
    req = RequirementsAgent(
        name="TestReqAgent",
        role="Test Requirements",
        goal="Test",
        backstory="Test",
        client=mock_client
    )
    
    arch = ArchitectureAgent(
        name="TestArchAgent",
        role="Test Architecture",
        goal="Test",
        backstory="Test",
        client=mock_client
    )
    
    code = CodeAgent(
        name="TestCodeAgent",
        role="Test Code",
        goal="Test",
        backstory="Test",
        client=mock_client
    )
    
    test = TestAgent(
        name="TestTestAgent",
        role="Test Tests",
        goal="Test",
        backstory="Test",
        client=mock_client
    )
    
    quality = QualityAgent(
        name="TestQualityAgent",
        role="Test Quality",
        goal="Test",
        backstory="Test",
        client=mock_client
    )
    
    cicd = CICDAgent(
        name="TestCICDAgent",
        role="Test CICD",
        goal="Test",
        backstory="Test",
        client=mock_client
    )
    
    return req, arch, code, test, quality, cicd


def test_requirements_agent_generates_spec(test_agents):
    """Test that requirements agent generates valid spec."""
    req = test_agents[0]
    
    user_story = "I want a simple user API"
    spec = req.generate_spec(user_story)
    
    assert isinstance(spec, dict)
    assert "title" in spec
    assert "functional_requirements" in spec
    assert "entities" in spec


def test_architecture_agent_proposes_design(test_agents):
    """Test that architecture agent proposes design."""
    arch = test_agents[1]
    
    spec = {"title": "Test API", "functional_requirements": ["CRUD"]}
    design = arch.propose_architecture(spec)
    
    assert isinstance(design, dict)
    assert "architecture_style" in design


def test_code_agent_generates_files(test_agents):
    """Test that code agent generates code files."""
    code = test_agents[2]
    
    spec = {
        "title": "Test API",
        "tech_choice": {"language": "python", "framework": "fastapi"}
    }
    files = code.generate_code_files(spec)
    
    assert isinstance(files, dict)
    assert len(files) > 0


def test_orchestrator_workflow(test_agents, tmp_path):
    """Test full orchestrator workflow."""
    req, arch, code, test, quality, cicd = test_agents
    
    orchestrator = Orchestrator(
        requirements_agent=req,
        architecture_agent=arch,
        code_agent=code,
        test_agent=test,
        quality_agent=quality,
        cicd_agent=cicd,
        project_root=str(tmp_path),
        enable_git=False,  # Disable git for testing
        enable_quality_checks=False  # Disable quality checks for speed
    )
    
    user_story = "Create a simple user management API"
    result = orchestrator.run(user_story)
    
    assert isinstance(result, dict)
    assert "spec" in result
    assert "code_written" in result
    assert result["spec"] is not None


def test_quality_agent_analyzes_code(test_agents):
    """Test quality agent analysis."""
    quality = test_agents[4]
    
    code_files = {
        "app/main.py": "from fastapi import FastAPI\napp = FastAPI()"
    }
    report = quality.analyze_code_quality(code_files)
    
    assert isinstance(report, dict)
    assert "quality_score" in report or "issues" in report


def test_cicd_agent_generates_pipeline(test_agents):
    """Test CI/CD agent pipeline generation."""
    cicd = test_agents[5]
    
    spec = {
        "tech_choice": {
            "language": "python",
            "framework": "fastapi",
            "test_framework": "pytest"
        }
    }
    pipeline = cicd.generate_pipeline(spec, {})
    
    assert isinstance(pipeline, dict)
    assert len(pipeline) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])