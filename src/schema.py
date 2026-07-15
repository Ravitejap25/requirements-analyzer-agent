"""
Typed representation of a triaged ticket, matching the shape produced by
ticket-triage-agent (Stage 2). Kept dependency-free so other repos can
import just this file if needed.
"""

from dataclasses import dataclass, field
from typing import List
import json


@dataclass
class TriagedTicket:
    issue_id: str
    category: str
    assigned_severity: str
    routed_team: str
    description: str
    affected_records: List[str] = field(default_factory=list)
    first_response_note: str = ""

    @staticmethod
    def load_from_file(path: str) -> List["TriagedTicket"]:
        with open(path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        return [TriagedTicket(**item) for item in raw]

    def to_prompt_line(self) -> str:
        records = ", ".join(self.affected_records)
        return (
            f"[{self.issue_id}] severity={self.assigned_severity} "
            f"team={self.routed_team} category={self.category} "
            f"records=({records}) :: {self.description} "
            f"| note: {self.first_response_note}"
        )
