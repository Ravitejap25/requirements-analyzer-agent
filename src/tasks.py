from crewai import Task


def build_extraction_task(agent, tickets_path: str) -> Task:
    return Task(
        description=(
            f"Load the triaged tickets from '{tickets_path}' using the "
            "Load Triaged Tickets tool. For each ticket, identify the "
            "underlying business need — the process, validation, or "
            "system gap that allowed this issue to occur — not just a "
            "restatement of the symptom."
        ),
        expected_output=(
            "A markdown list: for each issue_id, one sentence stating the "
            "underlying business need it points to."
        ),
        agent=agent,
    )


def build_structuring_task(agent, context_tasks) -> Task:
    return Task(
        description=(
            "Using the identified business needs, write structured "
            "requirements. For each, assign a unique ID (format: "
            "'REQ-<number>'), classify as Functional or Non-Functional, "
            "assign a priority (Must Have / Should Have / Could Have), "
            "and write clear, testable acceptance criteria. Trace each "
            "requirement back to the source issue_id(s) that motivated it."
        ),
        expected_output=(
            "A markdown table: req_id | type | priority | requirement | "
            "acceptance_criteria | source_issue_ids."
        ),
        agent=agent,
        context=context_tasks,
    )


def build_brd_task(agent, context_tasks) -> Task:
    return Task(
        description=(
            "Compile a full Business Requirements Document from the "
            "structured requirements. Include: (1) a 2-3 sentence "
            "executive summary of what's driving these requirements, "
            "(2) the full requirements table grouped by priority "
            "(Must Have first), (3) a 'Traceability' section mapping "
            "each requirement back to its source ticket(s), (4) a short "
            "'Open Questions' section for anything that needs stakeholder "
            "input before implementation. Save it using the Write BRD "
            "tool to 'output/requirements_doc.md'."
        ),
        expected_output=(
            "Confirmation the BRD was written to disk, plus the full "
            "document content."
        ),
        agent=agent,
        context=context_tasks,
    )
