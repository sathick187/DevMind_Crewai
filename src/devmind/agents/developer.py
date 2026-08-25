from crewai import Agent

from devmind.llm import create_llm

from devmind.tools.filesystem import (
    ListFilesTool,
    ReadFileTool,
)
from devmind.tools.terminal import TerminalTool



def create_developer():

    return Agent(
        role="Senior Python Developer",

        goal=(
            "Implement software requirements correctly "
            "inside the project workspace."
        ),

        backstory=(
            "You are an experienced Python backend developer "
            "specializing in FastAPI, clean architecture, "
            "testing, debugging, and maintainable code."
        ),

        llm=create_llm(),

        tools=[
            ListFilesTool(),
            ReadFileTool(),
            TerminalTool(),
        ],

        verbose=True,
    )