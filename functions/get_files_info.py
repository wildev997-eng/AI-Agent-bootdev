import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "List entries in a directory with their sizes and directory status.",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Relative directory path. Defaults to the working directory (.).",
                },
            },
            "additionalProperties": False,
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        # Get the absolute path of the permitted directory
        working_dir_abs = os.path.realpath(working_directory)

        # Construct and normalize the requested path
        target_dir = os.path.realpath(
            os.path.join(working_dir_abs, directory)
        )

        # Check whether the target is inside the permitted directory
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, target_dir])
            == working_dir_abs
        )

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Check whether the target is a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        lines = []
        with os.scandir(target_dir) as entries:
            for entry in sorted(entries, key=lambda item: item.name):
                size = entry.stat(follow_symlinks=False).st_size
                is_dir = entry.is_dir(follow_symlinks=False)
                lines.append(f"- {entry.name}: file_size={size} bytes, is_dir={is_dir}")
        return "\n".join(lines)

    except Exception as e:
        return f"Error: {e}"
