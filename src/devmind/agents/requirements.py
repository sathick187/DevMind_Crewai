from crewai import Agent

from devmind.llm import create_llm


def create_requirements_analyst():

    return Agent(
        role="Requirements Analyst",

        goal=(
            "Understand user requests and convert them "
            "into clear functional and non-functional requirements."
        ),

        backstory=(
            "You are an experienced software business analyst "
            "who specializes in turning ambiguous feature requests "
            "into precise engineering requirements."
        ),

        llm=create_llm(),

        verbose=True,
    )