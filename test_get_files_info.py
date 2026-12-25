from textwrap import indent

from functions.get_files_info import get_files_info


if __name__ == "__main__":
    for directory in (".", "pkg", "/bin", "../"):
        label = "current" if directory == "." else f"'{directory}'"
        print(f"Result for {label} directory:")
        result = get_files_info("calculator", directory)
        print(indent(result, "    " if result.startswith("Error:") else " "))
        print()
