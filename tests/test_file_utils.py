"""Comprehensive tests for file_utils module."""

import os
import json
import pytest
from pathlib import Path
from mylib.file_utils import (
    read_json,
    write_json,
    read_csv,
    write_csv,
    get_file_size,
    list_files,
    ensure_directory,
    safe_delete,
)


@pytest.fixture
def tmp_dir(tmp_path):
    """Provide a temporary directory for tests."""
    return tmp_path


class TestReadJson:
    def test_read_valid_json(self, tmp_dir):
        filepath = str(tmp_dir / "data.json")
        data = {"key": "value", "count": 42}
        with open(filepath, 'w') as f:
            json.dump(data, f)
        result = read_json(filepath)
        assert result == data

    def test_read_json_list(self, tmp_dir):
        filepath = str(tmp_dir / "list.json")
        data = [1, 2, 3, "four"]
        with open(filepath, 'w') as f:
            json.dump(data, f)
        result = read_json(filepath)
        assert result == data

    def test_read_nonexistent_file(self):
        with pytest.raises(FileNotFoundError):
            read_json("/nonexistent/path/file.json")

    def test_read_directory_raises(self, tmp_dir):
        with pytest.raises(ValueError, match="Not a file"):
            read_json(str(tmp_dir))

    def test_type_error(self):
        with pytest.raises(TypeError, match="Filepath must be a string"):
            read_json(123)


class TestWriteJson:
    def test_write_dict(self, tmp_dir):
        filepath = str(tmp_dir / "output.json")
        data = {"name": "test", "values": [1, 2, 3]}
        write_json(filepath, data)
        with open(filepath, 'r') as f:
            result = json.load(f)
        assert result == data

    def test_write_creates_parent_directories(self, tmp_dir):
        filepath = str(tmp_dir / "sub" / "dir" / "output.json")
        write_json(filepath, {"key": "val"})
        assert Path(filepath).exists()

    def test_write_custom_indent(self, tmp_dir):
        filepath = str(tmp_dir / "indented.json")
        write_json(filepath, {"a": 1}, indent=4)
        content = Path(filepath).read_text()
        assert "    " in content

    def test_type_error(self):
        with pytest.raises(TypeError, match="Filepath must be a string"):
            write_json(None, {})


class TestReadCsv:
    def test_read_valid_csv(self, tmp_dir):
        filepath = str(tmp_dir / "data.csv")
        with open(filepath, 'w', newline='') as f:
            f.write("name,age\nAlice,30\nBob,25\n")
        result = read_csv(filepath)
        assert len(result) == 2
        assert result[0] == {"name": "Alice", "age": "30"}
        assert result[1] == {"name": "Bob", "age": "25"}

    def test_read_nonexistent_csv(self):
        with pytest.raises(FileNotFoundError):
            read_csv("/nonexistent/file.csv")

    def test_type_error(self):
        with pytest.raises(TypeError, match="Filepath must be a string"):
            read_csv(42)


class TestWriteCsv:
    def test_write_basic_csv(self, tmp_dir):
        filepath = str(tmp_dir / "output.csv")
        data = [
            {"name": "Alice", "age": "30"},
            {"name": "Bob", "age": "25"},
        ]
        write_csv(filepath, data)
        result = read_csv(filepath)
        assert result == data

    def test_write_with_fieldnames(self, tmp_dir):
        filepath = str(tmp_dir / "ordered.csv")
        data = [{"b": "2", "a": "1"}]
        write_csv(filepath, data, fieldnames=["a", "b"])
        content = Path(filepath).read_text()
        assert content.startswith("a,b")

    def test_write_empty_data_raises(self, tmp_dir):
        filepath = str(tmp_dir / "empty.csv")
        with pytest.raises(ValueError, match="Data must not be empty"):
            write_csv(filepath, [])

    def test_write_creates_directories(self, tmp_dir):
        filepath = str(tmp_dir / "nested" / "dir" / "out.csv")
        data = [{"x": "1"}]
        write_csv(filepath, data)
        assert Path(filepath).exists()

    def test_type_error(self):
        with pytest.raises(TypeError, match="Filepath must be a string"):
            write_csv(123, [{"a": "1"}])


class TestGetFileSize:
    def test_get_size_of_file(self, tmp_dir):
        filepath = str(tmp_dir / "sized.txt")
        content = "hello world"
        with open(filepath, 'w') as f:
            f.write(content)
        size = get_file_size(filepath)
        assert size == len(content)

    def test_nonexistent_file(self):
        with pytest.raises(FileNotFoundError):
            get_file_size("/nonexistent/file.txt")

    def test_type_error(self):
        with pytest.raises(TypeError, match="Filepath must be a string"):
            get_file_size(None)


class TestListFiles:
    def test_list_all_files(self, tmp_dir):
        (tmp_dir / "a.txt").write_text("a")
        (tmp_dir / "b.py").write_text("b")
        (tmp_dir / "c.txt").write_text("c")
        subdir = tmp_dir / "sub"
        subdir.mkdir()
        (subdir / "d.txt").write_text("d")
        result = list_files(str(tmp_dir))
        assert len(result) == 3

    def test_list_with_extension_filter(self, tmp_dir):
        (tmp_dir / "a.txt").write_text("a")
        (tmp_dir / "b.py").write_text("b")
        (tmp_dir / "c.txt").write_text("c")
        result = list_files(str(tmp_dir), extension=".txt")
        assert len(result) == 2
        assert all(f.endswith(".txt") for f in result)

    def test_list_nonexistent_directory(self):
        with pytest.raises(FileNotFoundError):
            list_files("/nonexistent/dir")

    def test_list_file_not_directory(self, tmp_dir):
        filepath = str(tmp_dir / "file.txt")
        Path(filepath).write_text("text")
        with pytest.raises(ValueError, match="Not a directory"):
            list_files(filepath)

    def test_type_error(self):
        with pytest.raises(TypeError, match="Directory must be a string"):
            list_files(123)


class TestEnsureDirectory:
    def test_create_new_directory(self, tmp_dir):
        new_dir = str(tmp_dir / "new" / "nested" / "dir")
        result = ensure_directory(new_dir)
        assert Path(result).is_dir()

    def test_existing_directory(self, tmp_dir):
        result = ensure_directory(str(tmp_dir))
        assert Path(result).is_dir()

    def test_type_error(self):
        with pytest.raises(TypeError, match="Directory must be a string"):
            ensure_directory(None)


class TestSafeDelete:
    def test_delete_existing_file(self, tmp_dir):
        filepath = str(tmp_dir / "to_delete.txt")
        Path(filepath).write_text("delete me")
        assert safe_delete(filepath) is True
        assert not Path(filepath).exists()

    def test_delete_nonexistent_file(self, tmp_dir):
        filepath = str(tmp_dir / "not_here.txt")
        assert safe_delete(filepath) is False

    def test_delete_directory_raises(self, tmp_dir):
        with pytest.raises(ValueError, match="Not a file"):
            safe_delete(str(tmp_dir))

    def test_type_error(self):
        with pytest.raises(TypeError, match="Filepath must be a string"):
            safe_delete(None)
