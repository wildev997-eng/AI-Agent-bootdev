import subprocess
import sys
from pathlib import Path

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Execute a Python script with optional arguments and capture its output.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the Python script."
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": "Optional command-line arguments in order, excluding the script name."
                }
            },
            "required": ["file_path"],
            "additionalProperties": False
        }
    }
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    """Run a trusted script. The working directory does not sandbox its code."""
    try:
        root = Path(working_directory).resolve()
        target = (root / file_path).resolve()
        if not target.is_relative_to(root):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not target.is_file():
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py") or not target.name.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = [sys.executable, str(target)]
        if args:
            command.extend(args)

        result = subprocess.run(
            command, cwd=root, capture_output=True, text=True, timeout=30
        )
        output = []
        if result.returncode:
            output.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result.stderr:
            output.append("No output produced")
        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")
        return "\n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"
