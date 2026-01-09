#!/usr/bin/env python3
"""
TP GL4IA - Agentic AI Architecture for Software Development
Main entry point for the multi-agent system.
"""

import os
import sys
from dotenv import load_dotenv

from agents.base_agent import OpenAICompatibleClient, load_llm_config_from_env
from agents.requirements_agent import RequirementsAgent
from agents.architecture_agent import ArchitectureAgent
from agents.code_agent import CodeAgent
from agents.test_agent import TestAgent
from agents.quality_agent import QualityAgent
from agents.cicd_agent import CICDAgent
from agents.orchestrator import Orchestrator


def build_agents():
    """
    Initialize all agents with their configurations.
    """
    cfg = load_llm_config_from_env()
    client = OpenAICompatibleClient(cfg)

    requirements_agent = RequirementsAgent(
        name="RequirementsAgent",
        role="Business Analyst & Requirements Engineer",
        goal="Transform vague user stories into clear, implementable specifications",
        backstory="You are rigorous and pragmatic. You produce clear requirements with acceptance criteria in Gherkin format.",
        client=client,
    )

    architecture_agent = ArchitectureAgent(
        name="ArchitectureAgent",
        role="Software Architect",
        goal="Design clean, scalable software architectures",
        backstory="You propose appropriate architectural patterns and ensure alignment between requirements and implementation.",
        client=client,
    )

    code_agent = CodeAgent(
        name="CodeAgent",
        role="Senior Backend Engineer",
        goal="Generate clean, functional code from specifications",
        backstory="You write correct, well-structured Python code with FastAPI. No placeholders, only working code.",
        client=client,
    )

    test_agent = TestAgent(
        name="TestAgent",
        role="QA Engineer & Test Automation Specialist",
        goal="Generate comprehensive test suites",
        backstory="You create pytest tests covering CRUD operations and edge cases using FastAPI TestClient.",
        client=client,
    )

    quality_agent = QualityAgent(
        name="QualityAgent",
        role="Code Quality & Review Specialist",
        goal="Ensure code quality and suggest improvements",
        backstory="You analyze code for smells, complexity, and best practices violations. You provide actionable feedback.",
        client=client,
    )

    cicd_agent = CICDAgent(
        name="CICDAgent",
        role="DevOps & CI/CD Engineer",
        goal="Create automated pipelines for testing and deployment",
        backstory="You build GitHub Actions pipelines that run tests and quality checks automatically.",
        client=client,
    )

    return requirements_agent, architecture_agent, code_agent, test_agent, quality_agent, cicd_agent


def load_user_story(story_file: str = None) -> str:
    """
    Load user story from file or use default.
    """
    if story_file and os.path.exists(story_file):
        with open(story_file, "r", encoding="utf-8") as f:
            return f.read()
    
    # Default user story
    return """
En tant qu'utilisateur,
je veux une API REST pour gérer une bibliothèque de livres
afin de pouvoir créer, consulter, modifier et supprimer des livres.

Chaque livre a:
- id (unique)
- titre
- auteur
- année de publication
- ISBN

L'API doit permettre:
- Ajouter un nouveau livre
- Lister tous les livres
- Rechercher un livre par ID
- Mettre à jour les informations d'un livre
- Supprimer un livre
"""


def main():
    """
    Main execution flow.
    """
    print("""
╔══════════════════════════════════════════════════════════════╗
║                   TP GL4IA - AGENTIC AI                      ║
║          Architecture for AI-Powered Development             ║
╚══════════════════════════════════════════════════════════════╝
""")

    # Load environment
    load_dotenv()
    
    # Get project root
    project_root = os.path.dirname(os.path.abspath(__file__))
    
    # Load user story
    story_file = sys.argv[1] if len(sys.argv) > 1 else "examples/user_story_1.txt"
    user_story = load_user_story(story_file)
    
    print(f"📖 User Story Source: {story_file}")
    print(f"\n{'─'*60}")
    print(user_story)
    print(f"{'─'*60}\n")

    # Build agents
    print("🤖 Initializing agents...")
    req, arch, code, test, quality, cicd = build_agents()
    
    # Create orchestrator
    orchestrator = Orchestrator(
        requirements_agent=req,
        architecture_agent=arch,
        code_agent=code,
        test_agent=test,
        quality_agent=quality,
        cicd_agent=cicd,
        project_root=project_root,
        enable_git=True,
        enable_quality_checks=True
    )
    
    # Run workflow
    result = orchestrator.run(user_story)
    
    # Final output
    if result["success"]:
        print("\n✅ WORKFLOW COMPLETED SUCCESSFULLY!")
        print(f"\n📂 Generated files are in: {os.path.join(project_root, 'generated')}")
        print("\n🚀 Next steps:")
        print("   1. cd generated")
        print("   2. pip install -r requirements.txt")
        print("   3. uvicorn app.main:app --reload")
        print("   4. Open http://localhost:8000/docs")
    else:
        print("\n❌ WORKFLOW FAILED")
        if "error" in result:
            print(f"Error: {result['error']}")
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())