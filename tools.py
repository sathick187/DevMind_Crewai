from pathlib import Path

from crewai.tools import BaseTool


class ListFilesTool(BaseTool):
    name: str = "list_project_files"
    description: str = (
        "List files inside the DevMind workspace directory. "
        "Use this when you need to understand the project structure."
    )

    workspace: Path = Path("workspace")

    def _run(self) -> str:
        files = []

        for path in self.workspace.rglob("*"):
            if path.is_file():
                files.append(str(path.relative_to(self.workspace)))

        if not files:
            return "The workspace is empty."

        return "\n".join(sorted(files))