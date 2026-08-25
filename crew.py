import os

from dotenv import load_dotenv
from crewai import Agent, Crew, LLM, Process, Task
from tools import ListFilesTool

load_dotenv()


def create_llm():
    return LLM(
        model="gemini/gemini-3.1-flash-lite",
        api_key=os.getenv("GEMINI_API_KEY"),
    )
 

def create_python_teacher(llm):
    return Agent(
        role="Python Teacher",
        goal="Teach Python programming concepts clearly to beginners.",
        backstory=(
            "You are an experienced Python developer "
            "who specializes in teaching beginners."
        ),
        llm=llm,
        verbose=True,
    )


def create_api_teacher(llm):
    return Agent(
        role="API Teacher",
        goal="Teach API and FastAPI concepts clearly to Python developers.",
        backstory=(
            "You are an experienced backend developer "
            "who specializes in REST APIs and FastAPI."
        ),
        llm=llm,
        verbose=True,
    )


def create_python_task(python_teacher):
    return Task(
        description=(
            "Explain the most important Python concepts "
            "that a beginner should understand before "
            "learning backend development."
        ),
        expected_output=(
            "A clear beginner-friendly explanation of "
            "the important Python concepts needed for backend development."
        ),
        agent=python_teacher,
    )


def create_api_task(api_teacher, python_task):
    return Task(
        description=(
            "Explain what a REST API is and how FastAPI "
            "can be used to build one. Use the previous "
            "Python explanation as context."
        ),
        expected_output=(
            "A beginner-friendly explanation of REST APIs "
            "and FastAPI, including a simple FastAPI example."
        ),
        agent=api_teacher,
        context=[python_task],
    )


def create_crew():
    llm = create_llm()

    # Create our agents
    python_teacher = create_python_teacher(llm)
    api_teacher = create_api_teacher(llm)

    # Create our tasks
    python_task = create_python_task(python_teacher)
    api_task = create_api_task(api_teacher, python_task)

    # Create the Crew
    crew = Crew(
        agents=[
            python_teacher,
            api_teacher,
        ],
        tasks=[
            python_task,
            api_task,
        ],
        process=Process.sequential,
        verbose=True,
    )

    return crew
