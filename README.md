# CodeSprint Labs – Agentic AI Engineering & Automation Internship

This repository contains my task work and final project artifacts for the **Agentic AI Engineering Internship** at CodeSprint Labs. It is organised as a single internship workspace with a shared Python environment and shared environment configuration so tasks can be completed incrementally.

## Internship overview

- **Organization:** CodeSprint Labs
- **Role:** Agentic AI Engineering Intern
- **Duration:** 120 Hours
- **Period:** December 2026 – March 2027

## Repository structure

```text
codesprintlabs-agentic-ai-internship/
├── .venv/                         # Shared local Python environment (not committed)
├── .env                           # Shared local API credentials (not committed)
├── .env.example                   # Placeholder environment template
├── .gitignore
├── requirements.txt               # Shared Python dependencies
├── README.md
├── screenshots/                   # Evidence/screenshots (e.g., Task 1)
│   └── task1.png
├── task1-py-setup-llm-call/       # Task 1 (completed/submitted)
│   ├── .venv/                     # Original Task 1 local venv (kept; not committed)
│   ├── main.py
│   └── requirements.txt
└── task2-prompt-engineering/      # Task 2 (in progress)
    ├── README.md
    ├── prompt_v1.txt
    ├── prompt_v2.txt
    ├── prompt_v3.txt
    └── test-emails.json
```

Future task directories (Tasks 3–11 and the final project workspace) will be created when work on those tasks begins.

## Setup

### 1. Create/activate the shared virtual environment (Linux Fish shell)

From the repository root:

```fish
python -m venv .venv
source .venv/bin/activate.fish
```

If the shared `.venv` already exists, activate it with:

```fish
source .venv/bin/activate.fish
```

### 2. Install shared dependencies

```fish
python -m pip install -r requirements.txt
```

### 3. Configure environment variables

Create a local `.env` file in the repository root (or copy from `.env.example`) and set the required values:

```fish
cp .env.example .env
```

Required variable:

- `GROQ_API_KEY` – your Groq API key

Notes:

- `.env` is ignored by Git and must never be committed.
- Do not expose API keys in code, screenshots, or documentation.

## Running tasks

Run task scripts from the repository root (recommended) with the shared virtual environment activated.

### Task 1 – Python Setup & First LLM API Call

```fish
source .venv/bin/activate.fish
python task1-py-setup-llm-call/main.py
```

Task 1 also keeps its own `requirements.txt` as part of the approved submission record.

### Task 2 – Prompt Engineering (in progress)

Task 2 materials are in `task2-prompt-engineering/` (`test-emails.json` and prompt versions). Model response JSON files should be generated from real runs (not fabricated).

## Task status index

| Task | Description | Status |
|---|---|---|
| 01 | Python Setup & First LLM API Call | Completed (submitted, 96/100) |
| 02 | Prompt Engineering | In progress |
| 03 | Agent Loop | Pending |
| 04 | Tool Calling | Pending |
| 05 | Public API Integration | Pending |
| 06 | Memory | Pending |
| 07 | Retrieval-Augmented Generation (RAG) | Pending |
| 08 | Agent Framework | Pending |
| 09 | Multi-Agent Systems | Pending |
| 10 | Workflow Automation | Pending |
| 11 | Human-in-the-Loop & Guardrails | Pending |
| 12–15 | Final Team Project | Pending |

## Task 1 evidence

![Successful LLM API Response](screenshots/task1.png)

## Final project (planned)

**Project:** Internship Enquiry Assistant Agent

The final project workspace (backend, frontend, knowledge base, tests, and documentation) will be created when work on the final project begins.

---

*This repository is maintained as a record of learning and practical work throughout the internship.*
