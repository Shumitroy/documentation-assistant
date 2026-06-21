"""
Utility functions for reading files and saving outputs.
"""

from pathlib import Path


def read_text_file(file_path: str) -> str:
    """
    Read a UTF-8 text file.

    Args:
        file_path (str): Path to the file.

    Returns:
        str: File contents.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    return path.read_text(encoding="utf-8")


def save_output(content: str, output_path: str) -> None:
    """
    Save generated content to a file.

    Args:
        content (str): Content to save.
        output_path (str): Destination file path.
    """

    path = Path(output_path)

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    path.write_text(
        content,
        encoding="utf-8"
    )