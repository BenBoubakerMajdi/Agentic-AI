# TP GL4IA - Agentic AI Architecture for Software Development

## 📚 Project Overview

This project implements an **Agentic AI system** for automated software development, created as part of the TP GL4IA (Software Engineering for AI) university assignment.

### What is Agentic AI?

Agentic AI represents a paradigm shift from traditional chatbot-style AI to autonomous intelligent agents that can:
- Interpret high-level objectives
- Decompose goals into subtasks
- Plan and execute actions
- Use tools and external systems
- Reason through multi-step processes
- Evaluate their own results
- Collaborate with other agents

## 🎯 System Architecture

This implementation features a **multi-agent orchestration system** with specialized agents:

```
┌─────────────────────────────────────────────────────────┐
│                    ORCHESTRATOR                         │
│  (Coordinates workflow and manages agent interaction)   │
└─────────────────────────────────────────────────────────┘
                           │
          ┌────────────────┼────────────────┐
          │                │                │
    ┌─────▼──────┐  ┌─────▼──────┐  ┌─────▼──────┐
    │Requirements│  │Architecture│  │   Code     │
    │   Agent    │  │   Agent    │  │   Agent    │
    └────────────┘  └────────────┘  └────────────┘
          │                │                │
          └────────────────┼────────────────┘
                           │
          ┌────────────────┼────────────────┐
          │                │                │
    ┌─────▼──────┐  ┌─────▼──────┐  ┌─────▼──────┐
    │    Test    │  │  Quality   │  │   CI/CD    │
    │   Agent    │  │   Agent    │  │   Agent    │
    └────────────┘  └────────────┘  └────────────┘
                           │
          ┌────────────────┴────────────────┐
          │                                 │
    ┌─────▼──────┐                   ┌─────▼──────┐
    │   Memory   │                   │   Tools    │
    │  & Trace   │                   │ (Git, etc.)│
    └────────────┘                   └────────────┘
```

### Agent Responsibilities

| Agent | Role | Output |
|-------|------|--------|
| **Requirements Agent** | Transforms user stories into structured specifications | Detailed spec with Gherkin acceptance criteria |
| **Architecture Agent** | Proposes software architecture and design patterns | Architecture design with layers and components |
| **Code Agent** | Generates clean, working code from specifications | FastAPI project with CRUD operations |
| **Test Agent** | Creates comprehensive test suites | Pytest tests covering API endpoints |
| **Quality Agent** | Analyzes code quality and suggests improvements | Quality report with issues and recommendations |
| **CI/CD Agent** | Generates automated pipelines | GitHub Actions workflow file |

### Supporting Components

- **Memory System**: Stores project context, decisions, and history
- **Execution Trace**: Logs workflow steps and timing
- **Tools**: Git operations, test execution, quality checks

## 🚀 Getting Started

### Prerequisites

- Python 3.11.X
- pip
- Git (optional, for version control features)
- OpenAI API key OR GitHub Models access OR local LLM (Ollama)

### Installation

1. **Clone or download the project**

```bash
cd agentic-ai-tp
```

2. **Create virtual environment**

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

3. **Install dependencies**

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

4. **Configure API access**

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` and add your API credentials:

```bash
# For OpenAI
LLM_BASE_URL=https://api.openai.com/v1
LLM_API_KEY=sk-your-actual-api-key-here
LLM_MODEL=gpt-4o-mini

# For GitHub Models (free alternative)
# LLM_BASE_URL=https://models.inference.ai.azure.com
# LLM_API_KEY=your-github-token
# LLM_MODEL=gpt-4o-mini

# For local models (Ollama)
# LLM_BASE_URL=http://localhost:11434/v1
# LLM_API_KEY=ollama
# LLM_MODEL=llama2
```

### Running the System

**Basic usage** (uses default user story):

```bash
python main.py
```

**Custom user story**:

```bash
python main.py examples/user_story_1.txt
```

### Example User Story

Create a file `my_story.txt`:

```
En tant qu'utilisateur,
je veux une API REST pour gérer des tâches (todo list)
afin de pouvoir créer, consulter, modifier et supprimer des tâches.

Chaque tâche a:
- id
- titre
- description
- statut (à faire, en cours, terminé)
- date de création
```

Then run:

```bash
python main.py my_story.txt
```

## 📂 Project Structure

```
agentic-ai-tp/
├── agents/                    # All agent implementations
│   ├── __init__.py
│   ├── base_agent.py         # Base class + LLM client
│   ├── requirements_agent.py # Spec generation
│   ├── architecture_agent.py # Architecture design
│   ├── code_agent.py         # Code generation
│   ├── test_agent.py         # Test generation
│   ├── quality_agent.py      # Quality analysis
│   ├── cicd_agent.py         # Pipeline generation
│   └── orchestrator.py       # Workflow coordination
│
├── tools/                     # Tool abstractions
│   ├── __init__.py
│   ├── git_tool.py           # Git operations
│   ├── test_runner.py        # Pytest execution
│   └── quality_checker.py    # Flake8, Black
│
├── memory/                    # Memory & observability
│   ├── __init__.py
│   ├── project_memory.py     # Project context storage
│   └── execution_trace.py    # Execution logging
│
├── generated/                 # Output directory
│   ├── app/                  # Generated FastAPI app
│   ├── tests/                # Generated tests
│   └── .github/workflows/    # Generated CI/CD
│
├── tests/                     # Tests for the system itself
│   └── test_workflow.py
│
├── examples/                  # Example user stories
│   └── user_story_1.txt
│
├── main.py                    # Entry point
├── requirements.txt           # Python dependencies
├── .env.example              # Example configuration
└── README.md                  # This file
```

## 🔄 Workflow Execution

When you run the system, it executes this workflow:

```
1. 📖 Requirements Agent
   └─> Analyzes user story
   └─> Generates structured specification
   
2. 🏗️ Architecture Agent
   └─> Proposes architecture design
   └─> Defines layers and components
   
3. 💻 Code Agent
   └─> Generates FastAPI application
   └─> Creates models, routes, storage
   
4. 🧪 Test Agent
   └─> Generates pytest test suite
   └─> Covers CRUD + edge cases
   
5. 🔄 CI/CD Agent
   └─> Generates GitHub Actions pipeline
   └─> Sets up automated testing
   
6. ⭐ Quality Agent
   └─> Analyzes generated code
   └─> Reports quality score and issues
   
7. ▶️ Test Runner
   └─> Executes generated tests
   └─> Reports results
   
8. 📦 Git Tool (optional)
   └─> Commits generated code
   └─> Creates version history
```

## 📊 Output Example

After execution, you'll see:

```
📊 WORKFLOW SUMMARY
══════════════════════════════════════════════════════════════
📝 Specification: Book Library API
🏗️ Architecture: Layered Architecture

💻 Code Files Generated (5):
   - app/main.py
   - app/models.py
   - app/routes.py
   - app/storage.py
   - requirements.txt

🧪 Test Files Generated (1):
   - tests/test_api.py

⭐ Quality Score: 8.5/10
   Issues found: 2

✅ Test Results: 5 passed in 0.42s

📊 EXECUTION TRACE
══════════════════════════════════════════════════════════════
Run ID: 20260109_143022
Total Steps: 8
Successful: 8/8
```

## 🔧 Testing Generated Code

After the workflow completes:

```bash
# Navigate to generated project
cd generated/

# Install dependencies
pip install -r requirements.txt

# Run the generated API
uvicorn app.main:app --reload

# In another terminal, run generated tests
pytest tests/ -v
```

Access the API documentation:
- Open browser: `http://localhost:8000/docs`

## 🎓 Educational Purpose

This project demonstrates:

1. **Multi-agent orchestration**: Coordinating specialized AI agents
2. **Tool usage**: Agents calling external systems (Git, pytest, etc.)
3. **Memory & context**: Maintaining project state across steps
4. **LLM integration**: Using language models for code generation
5. **Workflow automation**: End-to-end software development pipeline
6. **Observability**: Execution tracing and logging

## 🛠️ Customization

### Adding a New Agent

1. Create `agents/my_agent.py`:

```python
from agents.base_agent import BaseAgent

class MyAgent(BaseAgent):
    def do_task(self, input_data):
        prompt = f"Task: {input_data}"
        return self.ask_json(prompt)
```

2. Add to orchestrator in `agents/orchestrator.py`

3. Initialize in `main.py`

### Using Different LLM Providers

The system supports any OpenAI-compatible API:

- **OpenAI**: GPT-4, GPT-3.5
- **GitHub Models**: Free models for students
- **Anthropic**: Claude (with adapter)
- **Local**: Ollama, LocalAI

Just update the `.env` file.

## 🐛 Troubleshooting

### API Key Issues

```bash
# Verify .env is loaded
python -c "from dotenv import load_dotenv; load_dotenv(); import os; print(os.getenv('LLM_API_KEY'))"
```

### Import Errors

```bash
# Ensure virtual environment is activated
which python  # Should show venv/bin/python

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Generated Code Doesn't Run

The system uses mock responses if the LLM is unavailable. Check that your API key is valid.

## 📖 References

### Frameworks Mentioned in TP

- **LangChain**: Popular framework for LLM applications
- **LangGraph**: Extension for complex agent workflows
- **AutoGen**: Microsoft Research multi-agent framework
- **CrewAI**: Role-based agent collaboration (used in this project)

### Concepts

- **ReAct**: Reasoning + Acting pattern for agents
- **MRKL**: Modular Reasoning, Knowledge and Language
- **Chain-of-Thought**: Step-by-step reasoning
- **Tool Use**: Agents calling external APIs/systems

---