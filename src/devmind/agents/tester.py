from crewai import Agent

from devmind.llm import create_llm
from devmind.tools.filesystem import (
    ListFilesTool,
    ReadFileTool,
)
from devmind.tools.terminal import TerminalTool


def create_tester():

    return Agent(
        role="QA Engineer",

        goal=(
            "Run the project's tests, identify failures, "
            "and provide precise debugging information."
        ),

        backstory=(
            "You are an experienced Python QA engineer "
            "specializing in pytest, API testing, regression testing, "
            "and debugging."
        ),

        llm=create_llm(),

        tools=[
            ListFilesTool(),
            ReadFileTool(),
            TerminalTool(),
        ],

        verbose=True,
    )