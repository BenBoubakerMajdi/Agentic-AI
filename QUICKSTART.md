# 🚀 Quick Start Guide

## Complete Setup in 5 Minutes

### Step 1: Environment Setup (2 minutes)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install everything
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 2: API Configuration (1 minute)

```bash
# Copy example config
cp .env.example .env

# Edit .env file and add your API key
# (Use any text editor)
```

**Your `.env` should look like this:**

```bash
LLM_BASE_URL=https://api.openai.com/v1
LLM_API_KEY=sk-proj-YOUR_ACTUAL_KEY_HERE
LLM_MODEL=gpt-4o-mini
```

### Step 3: Run! (30 seconds)

```bash
# Run with default example
python main.py

# Or with custom user story
python main.py examples/user_story_1.txt
```

### Step 4: Check Output (30 seconds)

```bash
# Navigate to generated code
cd generated/

# Install generated project dependencies
pip install -r requirements.txt

# Run the generated API
uvicorn app.main:app --reload
```

### Step 5: Test! (1 minute)

Open your browser to:
- **API Documentation**: http://localhost:8000/docs
- **Try the endpoints** in the interactive Swagger UI

Or run the generated tests:

```bash
cd generated/
pytest tests/ -v
```

---

## 🆘 Troubleshooting

### "ModuleNotFoundError"

```bash
# Make sure venv is activated (you should see (venv) in terminal)
# Reinstall dependencies
pip install -r requirements.txt
```

### "API key not found"

```bash
# Check .env exists
ls -la .env

# Verify API key is loaded
python -c "from dotenv import load_dotenv; load_dotenv(); import os; print(os.getenv('LLM_API_KEY'))"
```

### "No module named 'agents'"

```bash
# Make sure you're in the project root directory
# All commands should be run from where main.py is located
pwd  # Should show .../agentic-ai-tp
```

---

## 📱 One-Line Test

Verify everything works:

```bash
python -c "from agents.orchestrator import Orchestrator; print('✅ All good!')"
```

If you see `✅ All good!`, you're ready to run `python main.py`!

---

## 🎯 What Happens When You Run

```
Input: User Story (text file)
  ↓
Orchestrator coordinates 6 agents:
  1. Requirements → Structured Spec
  2. Architecture → Design
  3. Code → FastAPI App
  4. Tests → Pytest Suite
  5. CI/CD → GitHub Actions
  6. Quality → Analysis Report
  ↓
Output: Complete working project in generated/
```

---

## ✅ Expected Files After Run

```
generated/
├── app/
│   ├── main.py          # FastAPI app
│   ├── models.py        # Pydantic models
│   ├── routes.py        # API endpoints
│   └── storage.py       # Data storage
├── tests/
│   └── test_api.py      # API tests
├── .github/
│   └── workflows/
│       └── ci.yml       # CI/CD pipeline
├── requirements.txt     # Dependencies
└── README_generated.md  # How to use
```

---

## 🎓 For Your TP Presentation

**Live Demo Script:**

1. Show the user story file: `cat examples/user_story_1.txt`
2. Run the system: `python main.py`
3. Show the beautiful workflow execution
4. Navigate to generated/: `cd generated/`
5. Show generated code: `cat app/main.py`
6. Run the API: `uvicorn app.main:app --reload`
7. Open browser to http://localhost:8000/docs
8. Execute a POST/GET request in Swagger UI
9. Show memory: `cat ../memory/project_memory.json`
10. Show execution trace: `cat ../memory/execution_trace.json`

**Total demo time: 3-5 minutes** ✨

---

## 🔥 Pro Tips

1. **Mock Mode**: The system works even without an API key (uses mock responses)
2. **Memory Persists**: Each run is logged in `memory/` folder
3. **Git Integration**: Automatically commits generated code if Git is available
4. **Quality Checks**: Runs flake8 and black on generated code
5. **Test Execution**: Automatically runs the generated tests

---

**You're all set! Run `python main.py` and watch the magic happen! ✨**