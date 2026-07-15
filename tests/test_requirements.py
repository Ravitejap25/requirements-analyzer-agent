import os
from src.schema import TriagedTicket


def test_sample_tickets_exist():
    assert os.path.exists("data/triaged_tickets.json")


def test_sample_tickets_load():
    tickets = TriagedTicket.load_from_file("data/triaged_tickets.json")
    assert len(tickets) > 0
    assert all(t.issue_id for t in tickets)


def test_project_structure():
    assert os.path.exists("src/agents.py")
    assert os.path.exists("src/tasks.py")
    assert os.path.exists("src/crew.py")
    assert os.path.exists("src/tools.py")
    assert os.path.exists("src/schema.py")
    assert os.path.exists("main.py")
