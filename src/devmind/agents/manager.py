from crewai import Agent

from devmind.llm import create_llm


def create_project_manager():

    return Agent(
        role="Project Manager",

        goal=(
            "Coordinate the software development workflow "
            "and ensure every stage is completed."
        ),

        backstory=(
            "You are an experienced technical project manager "
            "who coordinates requirements, architecture, development, "
            "testing, and code review."
        ),

        llm=create_llm(),

        verbose=True,
    )