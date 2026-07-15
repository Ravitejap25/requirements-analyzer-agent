import os
from crewai import Agent, LLM
from src.tools import load_triaged_tickets, write_brd

llm = LLM(
    model=os.getenv("MODEL_NAME", "gpt-4o-mini"),
    temperature=0.2,
)


def build_extractor_agent() -> Agent:
    return Agent(
        role="Requirements Extraction Analyst",
        goal="Load triaged tickets and identify the underlying business "
             "need behind each one — not just the symptom, but what "
             "process or system change would actually prevent recurrence.",
        backstory=(
            "You are a business systems analyst with years of experience "
            "translating operational pain points into clear problem "
            "statements. You always ask 'what's the root cause?' before "
            "writing a single requirement."
        ),
        tools=[load_triaged_tickets],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )


def build_structurer_agent() -> Agent:
    return Agent(
        role="Requirements Structuring Analyst",
        goal="Convert each identified business need into properly "
             "structured functional and non-functional requirements, "
             "each with a unique ID, priority, and clear acceptance "
             "criteria.",
        backstory=(
            "You are meticulous about requirements hygiene: every "
            "requirement must be testable, unambiguous, and traceable "
            "back to the ticket that motivated it."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )


def build_brd_compiler_agent() -> Agent:
    return Agent(
        role="BRD Compiler",
        goal="Assemble all structured requirements into a polished, "
             "stakeholder-ready Business Requirements Document with an "
             "executive summary, prioritized requirement tables, and "
             "traceability back to source tickets.",
        backstory=(
            "You are the analyst who writes the document that goes in "
            "front of stakeholders and engineering leads. Clarity and "
            "structure matter more than exhaustive detail."
        ),
        tools=[write_brd],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )
