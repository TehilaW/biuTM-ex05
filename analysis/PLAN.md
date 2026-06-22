# Implementation Plan - biuTM-ex05 (CrewAI Finance Assistant)

This implementation plan outlines the design and execution strategy to build a state-of-the-art multi-agent financial assistant using **CrewAI**. It incorporates the requirements of **Lesson 8 (L08)** and addresses all critical feedback from previous assignments (ex01, ex02, ex03) to ensure a perfect **100/100** score.

---

## 🎯 Goal Description
Create a multi-agent system built on **CrewAI** that automates the analysis of incoming financial news/requests (via Gmail or manual input), performs real-time market research, sanitizes inputs for prompt injections, generates bilingual reports, tracks token consumption and monetary costs, evaluates performance, and provides a polished Streamlit interface.

---

## 🏗️ Architecture & Component Design

```mermaid
graph TD
    User([User / Gmail Input]) -->|Raw Input| Agent1[1. Cyber Security Sanitizer Agent]
    Agent1 -->|Sanitized Query| Agent2[2. Market Research Analyst Agent]
    Agent2 -->|Web Search / Market Data| Agent3[3. Portfolio Strategist Agent]
    Agent3 -->|Investment Recommendations| Agent4[4. Executive Editor & QA Agent]
    Agent4 -->|Final Report & Token Metrics| Output[Streamlit Dashboard / Gmail Reply]
    
    subgraph Schedulers / Sched
        Cron[Mac/Linux cron] -.->|Periodic Trigger| RunScript[main.py Run]
        TaskSched[Windows Task Scheduler] -.->|Periodic Trigger| RunScript
    end
```

### 1. The 4 Agents (CrewAI)
1. **Security & Input Sanitizer Agent (סוכן אבטחה וסינון קלט):**
   * **Role:** Cyber Security & Data Privacy Expert.
   * **Goal:** Inspect raw inputs/emails for prompt injections, malicious overrides (e.g. "ignore instructions"), and format compliance.
   * **Backstory:** An elite security officer for a premium Swiss bank, dedicated to protecting systems from social engineering and injection attacks.
2. **Market Research Analyst Agent (אנליסט מחקר שוק):**
   * **Role:** Senior Financial Researcher.
   * **Goal:** Research recent market data, stock prices, P/E ratios, and news for the requested assets using Google Search.
   * **Backstory:** An expert Wall Street researcher who gathers high-quality financial data points.
3. **Investment Strategist Agent (אסטרטג השקעות):**
   * **Role:** Portfolio Management Director.
   * **Goal:** Evaluate analyst data against mock portfolio guidelines and provide actionable Buy/Hold/Sell insights.
   * **Backstory:** A seasoned investment advisor with decades of experience managing high-net-worth portfolios.
4. **Executive Editor & Quality Controller Agent (עורך תוכן ובקרת איכות):**
   * **Role:** Managing Editor & QA Specialist.
   * **Goal:** Format the final report into a beautiful bilingual layout (Hebrew & English), perform an automated qualitative evaluation (score 1-10), and log token/cost metrics.
   * **Backstory:** A meticulous chief editor who ensures reports are grammatically perfect, structured, and free of hallucinations.

### 2. External Tooling
* **Gmail API:** For reading incoming investment requests/alerts and replying with the final generated report.
* **Google Search API (via SerperDevTool or custom request):** For fetching live stock prices and news.
* **Streamlit Web GUI:** Bilingual UI/UX (RTL/LTR support) showing live logs, portfolio settings, and historical execution stats.

### 3. Cyber Security Defense
* Dedicated **Sanitizer Agent** as the first gate.
* Strict schema validation and deterministic pipeline controls.
* Masking of sensitive API credentials (stored in `../rmi-privet-google-client/` and not checked into Git).

### 4. LLM Token & Cost Tracking
* Read `usage_metrics` from CrewAI's execution.
* Calculate costs in USD using standard Gemini API rates ($0.075 / 1M input tokens, $0.30 / 1M output tokens).
* Display costs directly on the Streamlit dashboard and log files.

### 5. Automated Evaluation Tool
* The Editor Agent evaluates the generated report on three parameters: **Accuracy**, **Completeness**, and **Safety/Sanitization**.
* Output a structured scorecard (1-10) with reasoning in the report.

---

## Proposed Changes

We will build the project inside the repository root.

### [NEW] Components

#### [NEW] [README.md](README.md)
* The main report in the root of the repository, containing system architecture, running guides, security defenses, and screenshots.

#### [NEW] [PRD.md](analysis/PRD.md)
* Product Requirements Document aligning product vision and technical constraints.

#### [NEW] [PLAN.md](analysis/PLAN.md)
* Implementation plan, listing files and design decisions.

#### [NEW] [TODO.md](analysis/TODO.md)
* Project checklist for task completion tracking.

#### [NEW] [main.py](src/main.py)
* The main execution script containing CrewAI setup, agents, tasks, tool hooks, and token cost calculation.

#### [NEW] [app.py](src/app.py)
* Streamlit dashboard with bilingual support, log streaming, and manual triggers.

#### [NEW] [gmail_client.py](src/gmail_client.py)
* Helper class using Google API client to check incoming mail and send results.

#### [NEW] [search_tool.py](src/search_tool.py)
* Tool for web research.

---

## Verification Plan

### Automated Tests
* Unit tests in `tests/test_sanitizer.py` verifying that:
  - Malicious inputs (prompt injections) are correctly flagged by the Sanitizer Agent.
  - Standard inputs are parsed correctly.
  - Token tracking calculations work.

### Manual Verification
* Run `python3 src/main.py` directly from the terminal to ensure execution runs sequentially without errors.
* Launch Streamlit app `streamlit run src/app.py` and verify:
  - Instant RTL/LTR switching.
  - Log tailing works and doesn't freeze the UI.
* Trigger a real Gmail transaction: send an email with "בדוק מניית AAPL" and verify the reply contains the bilingual report.
