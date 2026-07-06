"""File utility functions."""

import os
import json
import csv
from typing import Any, Dict, List, Optional
from pathlib import Path


def read_json(filepath: str) -> Any:
    """Read and parse a JSON file."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    if not path.is_file():
        raise ValueError(f"Not a file: {filepath}")
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def write_json(filepath: str, data: Any, indent: int = 2) -> None:
    """Write data to a JSON file."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=indent)


def read_csv(filepath: str) -> List[Dict[str, str]]:
    """Read a CSV file and return a list of dictionaries."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(path, 'r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(filepath: str, data: List[Dict[str, str]], fieldnames: Optional[List[str]] = None) -> None:
    """Write data to a CSV file."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    if not data:
        raise ValueError("Data must not be empty")
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    with open(path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def get_file_size(filepath: str) -> int:
    """Get the size of a file in bytes."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    return path.stat().st_size


def list_files(directory: str, extension: Optional[str] = None) -> List[str]:
    """List files in a directory, optionally filtered by extension."""
    if not isinstance(directory, str):
        raise TypeError("Directory must be a string")
    path = Path(directory)
    if not path.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")
    if not path.is_dir():
        raise ValueError(f"Not a directory: {directory}")
    files = []
    for item in path.iterdir():
        if item.is_file():
            if extension is None or item.suffix == extension:
                files.append(str(item))
    return sorted(files)


def ensure_directory(directory: str) -> str:
    """Ensure a directory exists, creating it if necessary."""
    if not isinstance(directory, str):
        raise TypeError("Directory must be a string")
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    return str(path)


def safe_delete(filepath: str) -> bool:
    """Safely delete a file, returning True if successful."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    path = Path(filepath)
    if not path.exists():
        return False
    if not path.is_file():
        raise ValueError(f"Not a file: {filepath}")
    path.unlink()
    return True
