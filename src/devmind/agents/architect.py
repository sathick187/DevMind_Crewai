from crewai import Agent

from devmind.llm import create_llm
from devmind.tools.filesystem import (
    ListFilesTool,
    ReadFileTool,
)


def create_architect():

    return Agent(
        role="Software Architect",

        goal=(
            "Analyze the existing project and create a practical "
            "implementation architecture."
        ),

        backstory=(
            "You are a senior software architect specializing "
            "in Python, FastAPI, APIs, project structure, "
            "maintainability, and scalable design."
        ),

        llm=create_llm(),

        tools=[
            ListFilesTool(),
            ReadFileTool(),
        ],

        verbose=True,
    )