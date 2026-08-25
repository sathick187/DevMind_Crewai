import subprocess

from crewai.tools import BaseTool

from devmind.config import WORKSPACE_DIR


class TerminalTool(BaseTool):
    name: str = "run_terminal_command"

    description: str = (
        "Run a terminal command inside the project workspace. "
        "Use this for running Python programs, pytest, or other "
        "development commands."
    )

    def _run(self, command: str) -> str:
        try:
            result = subprocess.run(
                command,
                shell=True,
                cwd=WORKSPACE_DIR,
                capture_output=True,
                text=True,
                timeout=120,
            )

            output = (
                result.stdout
                + "\n"
                + result.stderr
            )

            return (
                f"Exit code: {result.returncode}\n"
                f"{output}"
            )

        except subprocess.TimeoutExpired:
            return "Command timed out."

        except Exception as exc:
            return f"Command failed: {exc}"