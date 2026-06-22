# TODO list - biuTM-ex05

This is the project deliverables tracker.

- [x] **Phase 1: Project Initialization & Planning**
  - [x] Create project files structure
  - [x] Create `analysis/PLAN.md`
  - [x] Create `analysis/PRD.md`
  - [x] Create `analysis/TODO.md`
- [x] **Phase 2: Core Components**
  - [x] Implement `src/search_tool.py` for fetching Google Finance / News data
  - [x] Implement `src/gmail_client.py` for secure Gmail API email scanning & replies
  - [x] Implement `src/main.py` containing CrewAI pipeline:
    - [x] Security & Cyber Sanitizer Agent
    - [x] Market Research Analyst Agent
    - [x] Investment Strategist Agent
    - [x] Executive Editor & QA Agent
    - [x] Token usage tracking & cost logic
    - [x] Auto-evaluation scorecard
- [x] **Phase 3: Web Dashboard UI/UX**
  - [x] Implement `src/app.py` bilingual Streamlit GUI
  - [x] Log tailing/streaming implementation
  - [x] Configuration and settings page
- [x] **Phase 4: Validation & Quality Control**
  - [x] Implement unit tests in `tests/test_sanitizer.py`
  - [x] Verify cyber injection shielding
  - [x] Execute dry run on standard and edge case assets
- [x] **Phase 5: Documentation & Presentation**
  - [x] Capture dashboard and terminal execution screenshots (save to `docs/screenshots/`)
  - [x] Write detailed root-level `README.md` report
  - [x] Verify all credentials are excluded from Git history (.gitignore)
