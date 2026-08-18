import os

from dotenv import load_dotenv
from crewai import Agent, Crew, LLM, Process, Task


load_dotenv()


def create_llm():
    return LLM(
        model="gemini/gemini-3.1-flash-lite",
        api_key=os.getenv("GEMINI_API_KEY"),
    )


def create_python_teacher(llm):
    return Agent(
        role="Python Learning Assistant",
        goal="Explain Python programming concepts clearly to beginners.",
        backstory=(
            "You are an experienced Python developer "
            "who is excellent at teaching beginners."
        ),
        llm=llm,
        verbose=True,
    )


def create_function_task(agent):
    return Task(
        description=(
            "Explain what a Python function is to a complete beginner. "
            "Give a simple Python example."
        ),
        expected_output=(
            "A beginner-friendly explanation of Python functions "
            "with a simple Python example."
        ),
        agent=agent,
    )


def create_class_task(agent):
    return Task(
        description=(
            "Explain what a Python class is to a complete beginner. "
            "Give a simple Python example."
        ),
        expected_output=(
            "A beginner-friendly explanation of Python classes "
            "with a simple Python example."
        ),
        agent=agent,
    )


def create_comparison_task(agent, function_task, class_task):
    return Task(
        description=(
            "Compare Python functions and classes based on the "
            "previous explanations. Explain when a beginner "
            "would use each one."
        ),
        expected_output=(
            "A clear comparison between Python functions and classes "
            "with practical examples."
        ),
        agent=agent,
        context=[function_task, class_task],
    )


def create_crew():
    llm = create_llm()

    python_teacher = create_python_teacher(llm)

    function_task = create_function_task(python_teacher)
    class_task = create_class_task(python_teacher)
    comparison_task = create_comparison_task(
    python_teacher,
    function_task,
    class_task,
)

    crew = Crew(
        agents=[python_teacher],
        tasks=[
            function_task,
            class_task,
            comparison_task,
        ],
        process=Process.sequential,
        verbose=True,
    )

    return crew