# Product Requirements Document (PRD) - biuTM-ex05

## 1. Executive Summary
**Polyglot Finance Crew** is an autonomous, multi-agent intelligence system designed for individuals and management teams to monitor, analyze, and optimize investment decisions. The system periodically checks a Gmail inbox (or manual user queries) for financial asset requests (stocks, cryptocurrencies), executes live market analysis and research, sanitizes inputs to prevent cyber/prompt injection risks, evaluates its output quality, and sends a professional bilingual (Hebrew & English) report back to the user via Gmail and updates a dynamic local dashboard.

---

## 2. Goals & Success Criteria
* **Perfect Score (100/100):** Conduct code development, planning, validation, and documentation to the highest professional standards, strictly addressing all feedback comments from prior exercises.
* **Security & Cyber Safety:** Implement a zero-trust sanitizer agent that screens all raw user inputs before they propagate through the multi-agent system.
* **Token-Cost Transparency:** Maintain real-time tracking of token inputs/outputs and cost metrics.
* **Zero Personal Data Leakage:** Ensure credentials, API keys, and sensitive local environment files are completely ignored by Git and saved in external secure folders.
* **Polished User Experience:** A beautiful, responsive, bilingual RTL/LTR Streamlit dashboard that streams operational logs in real-time.

---

## 3. Component Architecture
The system consists of **4 distinct CrewAI agents** executing a sequential translation and analysis pipeline:

1. **Security & Input Sanitizer Agent:**
   - **Role:** Cyber Security Auditor
   - **Goal:** Prevent Prompt Injections (e.g., social engineering, instruction override attempts). Flag malicious inquiries and format outputs.
2. **Market Research Analyst Agent:**
   - **Role:** Financial Research Expert
   - **Goal:** Fetch market price, P/E ratio, market cap, and recent headlines for the target stock or asset.
3. **Investment Strategist Agent:**
   - **Role:** Portfolio Director
   - **Goal:** Assess data points against standard portfolio rules (buy/hold/sell) and compile strategy recommendations.
4. **Executive Editor & Quality Controller Agent:**
   - **Role:** Editor-in-Chief & QA Evaluator
   - **Goal:** Standardize the final report layout (Hebrew & English), perform qualitative evaluation score, and calculate token and cost usage.

---

## 4. Key Requirements & Features
* **Gmail Integration:** Scan for unread emails requesting asset analyses (e.g. "בדוק מניית TSLA"), process them in chronological order, and reply automatically.
* **Bilingual Local GUI:** Streamlit app displaying running status, logs, cost history, and manual trigger controls.
* **Token Cost Tracking:** Live tracker displaying input/output tokens and cost in USD.
* **Evaluation Scorecard:** Meticulous automated evaluation report included in the final output.
* **Cron/Task Schedulers:** Technical documentation and configurations for running the system continuously in background modes.
