# CodeSprint Labs – Agentic AI Engineering & Automation Internship

This repository contains my practical assignments and project work completed during the **Agentic AI Engineering & Automation Internship** at CodeSprint Labs.

## Internship Overview

- **Organization:** CodeSprint Labs
- **Role:** Agentic AI Engineering Intern
- **Duration:** 120 Hours
- **Period:** December 2026 – March 2027

## Task Progress

| Task | Description | Status |
|---|---|---|
| 01 | Python Setup & First LLM API Call | Completed |
| 02 | Prompt Engineering | Completed |
| 03 | Agent Loop | Completed |
| 04 | Tool Calling | Pending |
| 05 | Public API Integration | Pending |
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
 