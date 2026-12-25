from pathlib import Path

from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Read text from a file, truncating long files.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the file to read."
                }
            },
            "required": ["file_path"],
            "additionalProperties": False
        }
    }
}


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        root = Path(working_directory).resolve()
        target = (root / file_path).resolve()
        if not target.is_relative_to(root):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not target.is_file():
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with target.open(encoding="utf-8") as file:
            content = file.read(MAX_CHARS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
    except Exception as error:
        return f"Error: {error}"
