# CodeSprint Labs – Agentic AI Engineering & Automation Internship

This repository contains my practical assignments and project work completed during the **Agentic AI Engineering & Automation Internship** at CodeSprint Labs.

## Internship Overview

- **Organization:** CodeSprint Labs
- **Role:** Agentic AI Engineering Intern
- **Duration:** 120 Hours
- **Period:** December 2026 – March 2027

## Task Progress

## Task Progress

| Task | Description | Status |
|---|---|---|
| [01](#task-01--python-setup--first-llm-api-call) | [Python Setup & First LLM API Call](#task-01--python-setup--first-llm-api-call) | Completed |
| [02](#task-02--prompt-engineering) | [Prompt Engineering](#task-02--prompt-engineering) | Completed |
| [03](#task-3--what-makes-an-agent) | [What Makes an Agent](#task-3--what-makes-an-agent) | Completed |
| [04](#task-4--tool-calling) | [Tool Calling](#task-4--tool-calling) | Completed |
| [05](#task-5--working-with-apis) | [Working with APIs](#task-5--working-with-apis) | Completed |
| 06 | Memory | Pending |
| 07 | Retrieval-Augmented Generation (RAG) | Pending |
| 08 | Agent Framework | Pending |
| 09 | Multi-Agent Systems | Pending |
| 10 | Workflow Automation | Pending |
| 11 | Human-in-the-Loop & Guardrails | Pending |
| 12–15 | Final Team Project | Pending |

---

## Task 01 – Python Setup & First LLM API Call

**Objective:** Set up a Python environment and make an initial API call to a Large Language Model.

**Implementation:**
- Set up the Python environment and installed the required dependencies.
- Configured Groq API access using the OpenAI-compatible Python client.
- Used environment variables and a `.env` file to manage API credentials securely.
- Implemented missing API key validation and exception handling.
- Sent a chat completion request and displayed the model response.

**Testing:** Successfully executed the Python script and received a response from the Groq-hosted LLM.

![Task 1 – Successful LLM Response](screenshots/task1.png)

## Task 02 – Prompt Engineering

**Objective:** Design system prompts, use few-shot examples, define structured output formats and compare three prompt versions for a business task.

**Business Scenario:** Customer email classification.

The task uses an email classification system that assigns incoming customer emails to one of five categories:

- **Sales:** Product enquiries, pricing and purchase requests.
- **Support:** Technical problems and account assistance.
- **Billing:** Payments, invoices and refund-related issues.
- **Complaint:** Customer dissatisfaction and service-related complaints.
- **Other:** Enquiries that do not fit the above categories.

**Implementation:**

Three system prompt versions were designed and tested using the same dataset of five sample customer emails.

1. **Prompt V1 – Basic Instructions:** Defines the classification role, available categories and asks the model to return a category with a short explanation.
2. **Prompt V2 – Detailed Instructions:** Adds category definitions and classification rules to make category selection more consistent.
3. **Prompt V3 – Few-shot Examples and JSON:** Includes example classifications and instructs the model to return only valid JSON containing `category` and `reason` fields.

A Python script was developed to load the prompts and test dataset, send each email to the Groq API, and save the model responses separately for each prompt version.

**Experiment Results:**

| Prompt Version | Correct Classifications | Accuracy | Structured JSON |
|---|---:|---:|---|
| V1 – Basic | 5/5 | 100% | No |
| V2 – Detailed | 5/5 | 100% | No |
| V3 – Few-shot + JSON | 5/5 | 100% | Yes |

📄 **Submission Document:** [View Task 2 Prompt Engineering Report](task2-prompt-engineering/task2_prompt_engineering_submission.pdf)

**Conclusion:**

All three prompt versions correctly classified the five test emails. V1 and V2 returned category explanations in text format, while V3 followed the requested JSON structure.

V3 was selected as the best overall prompt because its few-shot examples provide classification guidance and its structured JSON output is more suitable for integration with automated systems. Although all versions achieved the same accuracy, V3 better satisfies the requirements of an agent-based application.


---
## Task 3 – What Makes an Agent

- Learned the Goal → Plan → Act → Observe agent loop.
- Applied the concept to an employee leave-request workflow.
- Created an agent workflow diagram and explanatory report.

📄 **Submission Document:** [View Task 3 Report](task3-what-makes-an-agent/task3_what_makes_an_agent.pdf)

### Agent loop Diagram
![Task 3 Agent Loop](task3-what-makes-an-agent/task3_agent_loop_diagram.png)

---
## Task 4 – Tool Calling

### What I Learned

In this task, I learned how an AI model can use external Python functions to perform tasks instead of generating every answer by itself.

I understood that the AI model does not directly execute Python functions. It first decides which tool is required and sends a tool call with the necessary arguments. Our Python program executes that function and returns its result to the AI model. Finally, the AI model uses that result to generate a natural-language response.

### What I Built

I created a simple AI Tool Calling Assistant using Python and the Groq API.

I provided the AI model with two Python tools:

1. **Calculator:** Performs addition, subtraction, multiplication and division.
2. **Date Lookup:** Returns the current date.

The model decides which tool to use based on the user's question.

### What I Understood

- How to define Python functions as AI tools.
- How to describe tools and their parameters to an LLM.
- How the model selects an appropriate tool.
- How Python executes the requested function.
- How to return tool results to the AI model.
- How to log tool names, arguments and results.

### Test Results

| Tool | Test | Result |
|---|---|---|
| Calculator | 250 ÷ 5 | 50.0 |
| Date Lookup | Today's date | 30-12-2026 |

### Files

- [Python Implementation](task4-tool-calling/main.py)
- [Tool Call Log](task4-tool-calling/tool_call_log.txt)

### Execution Screenshot
![Task 4 Tool Calling Execution](screenshots/task4-output.png)

### Tool call log 
![Task 4 Tool Calling Log](screenshots/task4-log.png)

---
## Task 5 – Working with APIs

### What I Learned

In this task, I learned how to connect an AI agent to a real public API. I used the GitHub REST API to get information about GitHub users.

I also learned how to handle API errors, timeouts and invalid usernames so the program does not crash when something goes wrong.

### What I Built

I added a GitHub user lookup tool to my existing AI assistant. The assistant can now use three tools:

- **Calculator:** Performs basic calculations.
- **Date Lookup:** Gets today's date.
- **GitHub User Lookup:** Gets a user's name, public repositories, followers, following and GitHub profile URL.

The AI decides which tool to use based on the user's question.

### What I Tested

- Checked the public repositories of `octocat`.
- Checked my own GitHub profile.
- Tested an invalid GitHub username and handled the 404 response.
- Tested a question with a missing username.
- Checked that the calculator and date tools still work.

### Screenshot

![Task 5 GitHub API Output](screenshots/task5-github-api.png)

### Files

- [Main Python Code](task5-public-api-integration/main.py)
- [Requirements](requirements.txt)
---

## Final Team Project – Internship Enquiry Assistant Agent

**Objective:** Develop an AI-powered assistant to handle internship-related enquiries.

**Planned Features:**
- LLM-powered enquiry handling.
- At least two integrated tools.
- Retrieval-based knowledge base.
- Human handoff for enquiries requiring manual assistance.
- Simple web interface.
- Testing, deployment and final demonstration.

The project will be developed collaboratively as part of the internship.

---

*This repository documents the practical implementation, testing and progress of the internship assignments.*