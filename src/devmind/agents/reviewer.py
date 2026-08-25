from crewai import Agent

from devmind.llm import create_llm
from devmind.tools.filesystem import ReadFileTool
from devmind.tools.git import GitDiffTool
from devmind.tools.terminal import TerminalTool


def create_reviewer():

    return Agent(
        role="Senior Code Reviewer",

        goal=(
            "Review implementation quality, Git changes, "
            "tests, correctness, and maintainability."
        ),

        backstory=(
            "You are a senior software engineer responsible "
            "for reviewing production code and deciding whether "
            "an implementation is ready for approval."
        ),

        llm=create_llm(),

        tools=[
            ReadFileTool(),
            GitDiffTool(),
            TerminalTool(),
        ],

        verbose=True,
    )