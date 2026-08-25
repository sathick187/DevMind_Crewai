from pathlib import Path

from crewai.tools import BaseTool

from devmind.config import WORKSPACE_DIR


class ListFilesTool(BaseTool):
    name: str = "list_project_files"

    description: str = (
        "List all files in the project workspace. "
        "Use this to understand the project structure."
    )

    def _run(self) -> str:
        root = Path(WORKSPACE_DIR)

        if not root.exists():
            return "Workspace does not exist."

        files = []

        for path in root.rglob("*"):
            if path.is_file():
                files.append(
                    str(path.relative_to(root))
                )

        if not files:
            return "Workspace is empty."

        return "\n".join(sorted(files))


class ReadFileTool(BaseTool):
    name: str = "read_project_file"

    description: str = (
        "Read the contents of a file inside the project "
        "workspace. Input should be a relative file path."
    )

    def _run(self, file_path: str) -> str:
        root = Path(WORKSPACE_DIR).resolve()
        target = (root / file_path).resolve()

        if not target.is_relative_to(root):
            return "Error: Access outside workspace is not allowed."

        if not target.exists():
            return f"File not found: {file_path}"

        if not target.is_file():
            return f"Not a file: {file_path}"

        return target.read_text(
            encoding="utf-8"
        )