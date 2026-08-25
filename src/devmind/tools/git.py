import subprocess

from crewai.tools import BaseTool

from devmind.config import WORKSPACE_DIR


class GitDiffTool(BaseTool):
    name: str = "git_diff"

    description: str = (
        "Show the current Git diff of the project. "
        "Use this during code review."
    )

    def _run(self) -> str:
        try:
            result = subprocess.run(
                ["git", "diff"],
                cwd=WORKSPACE_DIR,
                capture_output=True,
                text=True,
                timeout=60,
            )

            if result.returncode != 0:
                return result.stderr

            return result.stdout or "No Git changes found."

        except Exception as exc:
            return f"Git diff failed: {exc}"