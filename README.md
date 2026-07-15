# Requirements Analyzer Agent

[![CI](https://github.com/Ravitejap25/requirements-analyzer-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/Ravitejap25/requirements-analyzer-agent/actions)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/)
[![CrewAI](https://img.shields.io/badge/framework-CrewAI-orange)](https://www.crewai.com/)

> **Part of the Business Ops Agent Suite** — Stage 3: Analyze.
> Upstream: [ticket-triage-agent](https://github.com/Ravitejap25/ticket-triage-agent) · Downstream: `self-healing-pipeline-agent` *(coming soon)*

A 3-agent pipeline that turns triaged operational issues into a **stakeholder-ready Business Requirements Document (BRD)** — with traceability back to the original tickets and testable acceptance criteria for every requirement.

## Why this project

This is the step most automation demos skip: turning "here's what's broken" into "here's what to build." A Business Systems Analyst's real value is in that translation — this agent formalizes it, going from raw ticket data straight to a document an engineering team could actually implement against.

## Business Ops Agent Suite

```mermaid
flowchart LR
    A[1. Intake<br/>data-pipeline] --> B[2. Triage<br/>ticket-triage-agent]
    B --> C[3. Analyze<br/>requirements-analyzer-agent<br/>this repo]
    C --> D[4. Resolve<br/>self-healing-pipeline-agent]
    D -.fixes loop back to.-> A

    K[(Knowledge Layer<br/>document-qa-rag)]
    K -.policy lookups.-> B
    K -.policy lookups.-> C
    K -.policy lookups.-> D

    style C fill:#f7b84f,color:#fff
    style K fill:#4f8ef7,color:#fff
```

| # | Repo | Role | Type |
|---|---|---|---|
| 1 | [multi-agent-data-pipeline](https://github.com/Ravitejap25/multi-agent-data-pipeline) | Extract, validate, and report on raw business data | Pipeline stage |
| 2 | [ticket-triage-agent](https://github.com/Ravitejap25/ticket-triage-agent) | Classify and route flagged issues | Pipeline stage |
| **3** | **`requirements-analyzer-agent`** (this repo) | Turn triaged issues into structured requirements | Pipeline stage |
| 4 | `self-healing-pipeline-agent` *(coming soon)* | Diagnose and fix root causes, closing the loop | Pipeline stage |
| — | [document-qa-rag](https://github.com/Ravitejap25/document-qa-rag) | Answers policy questions with citations; grounds decisions in stages 2–4 | Shared service |

## Architecture (this repo)

```mermaid
flowchart LR
    A[triaged_tickets.json] --> B[Extraction Agent]
    B --> C[Structuring Agent]
    C --> D[BRD Compiler Agent]
    D --> E[output/requirements_doc.md]
```

| Agent | Responsibility |
|---|---|
| **Extraction** | Identifies the underlying business need behind each ticket — root cause, not symptom |
| **Structuring** | Converts each need into a formal requirement: ID, type (Functional/Non-Functional), priority, testable acceptance criteria |
| **BRD Compiler** | Assembles everything into a polished document with executive summary, prioritized tables, traceability, and open questions |

## Getting Started

```bash
git clone https://github.com/Ravitejap25/requirements-analyzer-agent.git
cd requirements-analyzer-agent
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # add your OPENAI_API_KEY
python main.py
```

Output lands in `output/requirements_doc.md`.

### Run tests
```bash
pytest tests/ -v
```

## Connecting to the Triage Agent

`data/triaged_tickets.json` is a **sample** file matching the output shape
of [ticket-triage-agent](https://github.com/Ravitejap25/ticket-triage-agent).
To wire the two together for real, point this repo's `TICKETS_PATH` (in
`main.py`) at the triage agent's actual output, or extend that repo to
export its tickets as JSON alongside its markdown report — the same
pattern used to connect Stage 1 to Stage 2.

## Sample Output

```markdown
## Requirements (Must Have)

| req_id | type | priority | requirement | acceptance_criteria | source_issue_ids |
|---|---|---|---|---|---|
| REQ-1 | Functional | Must Have | System shall enforce a mandatory quantity field on order entry | Order cannot be saved with a null/empty quantity field | DQ-1003, DQ-1010 |
| REQ-2 | Functional | Must Have | System shall flag negative quantities for review before posting | Any order with quantity < 0 is routed to a review queue instead of auto-posting | DQ-1006 |

## Open Questions
- Should negative quantities ever be valid (e.g. for returns), or should returns use a separate transaction type entirely?
```

## Tech Stack

- **CrewAI** for agent orchestration
- **OpenAI API** (swappable via `MODEL_NAME`)
- **Python 3.11+**

## License

MIT
