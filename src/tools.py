import os
from crewai.tools import tool
from src.schema import TriagedTicket


@tool("Load Triaged Tickets")
def load_triaged_tickets(file_path: str) -> str:
    """
    Loads triaged tickets from a JSON file (matching the schema produced by
    ticket-triage-agent) and returns them as a formatted list. Use this
    first to see what needs to be turned into requirements.
    """
    if not os.path.exists(file_path):
        return f"ERROR: File not found at {file_path}"

    tickets = TriagedTicket.load_from_file(file_path)
    lines = [t.to_prompt_line() for t in tickets]
    return f"Loaded {len(tickets)} triaged tickets:\n" + "\n".join(lines)


@tool("Write BRD")
def write_brd(content: str, output_path: str = "output/requirements_doc.md") -> str:
    """
    Writes the final Business Requirements Document (BRD) to a markdown
    file at output_path.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"BRD written to {output_path}"
