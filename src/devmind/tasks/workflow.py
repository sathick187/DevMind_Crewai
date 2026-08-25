from crewai import Crew, Process, Task

# from devmind.agents.manager import create_project_manager
# from devmind.agents.requirements import (
#     create_requirements_analyst,
# )
# from devmind.agents.architect import create_architect
# from devmind.agents.developer import create_developer
# from devmind.agents.tester import create_tester
# from devmind.agents.reviewer import create_reviewer

# from devmind.config import MAX_RETRIES

from devmind.agents.manager import create_project_manager
from devmind.agents.requirements import create_requirements_analyst
from devmind.agents.architect import create_architect
from devmind.agents.developer import create_developer
from devmind.agents.tester import create_tester
from devmind.agents.reviewer import create_reviewer

from devmind.config import MAX_RETRIES
class DevMindWorkflow:

    def __init__(self):

        self.manager = create_project_manager()
        self.requirements = create_requirements_analyst()
        self.architect = create_architect()
        self.developer = create_developer()
        self.tester = create_tester()
        self.reviewer = create_reviewer()

    def run(self, user_request: str):

        print("\n[1/5] Analyzing requirements...")

        requirements_task = Task(
            description=(
                f"Analyze this user request:\n\n"
                f"{user_request}\n\n"
                "Identify functional requirements, "
                "non-functional requirements, inputs, outputs, "
                "constraints, and acceptance criteria."
            ),
            expected_output=(
                "A structured software requirements specification."
            ),
            agent=self.requirements,
        )

        requirements_crew = Crew(
            agents=[self.requirements],
            tasks=[requirements_task],
            process=Process.sequential,
            verbose=True,
        )

        requirements_result = requirements_crew.kickoff()

        print("\n[2/5] Designing architecture...")

        architecture_task = Task(
            description=(
                "Analyze the requirements below and inspect the "
                "existing workspace before creating an implementation plan.\n\n"
                f"Requirements:\n{requirements_result}"
            ),
            expected_output=(
                "A detailed implementation plan including files "
                "to create or modify, dependencies, API design, "
                "and implementation steps."
            ),
            agent=self.architect,
        )

        architecture_crew = Crew(
            agents=[self.architect],
            tasks=[architecture_task],
            process=Process.sequential,
            verbose=True,
        )

        architecture_result = architecture_crew.kickoff()

        print("\n[3/5] Implementing feature...")

        development_task = Task(
            description=(
                "Implement the requested feature inside the workspace.\n\n"
                f"User request:\n{user_request}\n\n"
                f"Requirements:\n{requirements_result}\n\n"
                f"Architecture:\n{architecture_result}\n\n"
                "Inspect the existing project first. "
                "Modify or create files as required. "
                "Run basic validation after implementation."
            ),
            expected_output=(
                "A completed implementation with a summary of "
                "files created or modified."
            ),
            agent=self.developer,
        )

        development_crew = Crew(
            agents=[self.developer],
            tasks=[development_task],
            process=Process.sequential,
            verbose=True,
        )

        development_result = development_crew.kickoff()

        for attempt in range(1, MAX_RETRIES + 1):

            print(
                f"\n[4/5] Testing "
                f"(attempt {attempt}/{MAX_RETRIES})..."
            )

            testing_task = Task(
                description=(
                    "Inspect the implementation and run the project's "
                    "pytest test suite. If tests do not exist, create "
                    "appropriate tests where necessary.\n\n"
                    f"Implementation:\n{development_result}"
                ),
                expected_output=(
                    "Detailed test results including whether the "
                    "implementation passes or fails."
                ),
                agent=self.tester,
            )

            testing_crew = Crew(
                agents=[self.tester],
                tasks=[testing_task],
                process=Process.sequential,
                verbose=True,
            )

            testing_result = testing_crew.kickoff()

            print("\n[5/5] Reviewing implementation...")

            review_task = Task(
                description=(
                    "Review the implementation using the Git diff, "
                    "source files, and test results.\n\n"
                    f"User request:\n{user_request}\n\n"
                    f"Requirements:\n{requirements_result}\n\n"
                    f"Architecture:\n{architecture_result}\n\n"
                    f"Test results:\n{testing_result}\n\n"
                    "Return exactly one of:\n"
                    "PASS\n"
                    "FAIL\n\n"
                    "Then explain the decision."
                ),
                expected_output=(
                    "A review decision of PASS or FAIL followed by "
                    "a concise explanation."
                ),
                agent=self.reviewer,
            )

            review_crew = Crew(
                agents=[self.reviewer],
                tasks=[review_task],
                process=Process.sequential,
                verbose=True,
            )

            review_result = review_crew.kickoff()

            print("\n===== REVIEW =====")
            print(review_result)

            if "PASS" in str(review_result).upper():
                print("\n================================")
                print("       DEVMIND APPROVED")
                print("================================")
                return

            if attempt == MAX_RETRIES:
                print("\nMaximum retries reached.")
                print("Implementation was not approved.")
                return

            print("\nReviewer rejected the implementation.")
            print("Sending work back to Developer...")

            fix_task = Task(
                description=(
                    "Fix the implementation based on the test "
                    "and code-review feedback.\n\n"
                    f"Test results:\n{testing_result}\n\n"
                    f"Review:\n{review_result}\n\n"
                    "Inspect the existing files, fix the problems, "
                    "and run appropriate tests."
                ),
                expected_output=(
                    "A corrected implementation with a summary "
                    "of the fixes."
                ),
                agent=self.developer,
            )

            fix_crew = Crew(
                agents=[self.developer],
                tasks=[fix_task],
                process=Process.sequential,
                verbose=True,
            )

            development_result = fix_crew.kickoff()