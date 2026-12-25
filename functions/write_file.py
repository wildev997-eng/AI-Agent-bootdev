from pathlib import Path

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Create or overwrite a text file, creating missing parent directories.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the file to write."
                },
                "content": {
                    "type": "string",
                    "description": "Complete text to write to the file."
                }
            },
            "required": ["file_path", "content"],
            "additionalProperties": False
        }
    }
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        root = Path(working_directory).resolve()
        target = (root / file_path).resolve()
        if not target.is_relative_to(root):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if target.is_dir():
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("w", encoding="utf-8") as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as error:
        return f"Error: {error}"
