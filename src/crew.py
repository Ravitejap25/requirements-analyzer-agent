from crewai import Crew, Process
from src.agents import (
    build_extractor_agent,
    build_structurer_agent,
    build_brd_compiler_agent,
)
from src.tasks import (
    build_extraction_task,
    build_structuring_task,
    build_brd_task,
)


def run_requirements_analysis(tickets_path: str) -> str:
    extractor = build_extractor_agent()
    structurer = build_structurer_agent()
    compiler = build_brd_compiler_agent()

    extraction_task = build_extraction_task(extractor, tickets_path)
    structuring_task = build_structuring_task(structurer, context_tasks=[extraction_task])
    brd_task = build_brd_task(compiler, context_tasks=[extraction_task, structuring_task])

    crew = Crew(
        agents=[extractor, structurer, compiler],
        tasks=[extraction_task, structuring_task, brd_task],
        process=Process.sequential,
        verbose=True,
    )

    return crew.kickoff()
