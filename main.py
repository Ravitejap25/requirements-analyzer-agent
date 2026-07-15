"""
Requirements Analyzer Agent
----------------------------
Part of the Business Ops Agent Suite, Stage 3: Analyze.
Consumes triaged tickets from ticket-triage-agent (Stage 2) and produces
a structured Business Requirements Document (BRD).

Run with:
    python main.py
"""

from dotenv import load_dotenv
from src.crew import run_requirements_analysis

load_dotenv()

TICKETS_PATH = "data/triaged_tickets.json"


def main():
    print(f"Analyzing tickets from: {TICKETS_PATH}\n{'=' * 50}")
    result = run_requirements_analysis(TICKETS_PATH)
    print("\n" + "=" * 50)
    print("REQUIREMENTS ANALYSIS COMPLETE")
    print("=" * 50)
    print(result)


if __name__ == "__main__":
    main()
