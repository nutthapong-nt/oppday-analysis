from pathlib import Path


def get_all_files(directory: str):
    base_path = Path(directory)
    return [
        str(file)
        for file in base_path.rglob("*.txt")
        if file.is_file() and not str(file).startswith(".")
    ]
