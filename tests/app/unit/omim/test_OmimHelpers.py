import os
import tempfile
from src.app.omim.OmimApi import OmimHelpers

def test_remove_lines_starting_with_hash_removes_hash_lines():
    content = "# comment line\nactual data line 1\n   # indented comment\nactual data line 2\n"
    expected = "actual data line 1\nactual data line 2\n"
    with tempfile.NamedTemporaryFile(mode='r+', delete=False, encoding='utf-8') as tmp:
        tmp.write(content)
        tmp_in = tmp.name
    with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as tmp:
        tmp_out = tmp.name
    try:
        OmimHelpers.remove_lines_starting_with_hash(tmp_in, tmp_out)
        with open(tmp_out, 'r', encoding='utf-8') as f:
            result = f.read()
        assert result == expected
    finally:
        os.remove(tmp_in)
        os.remove(tmp_out)

def test_remove_lines_starting_with_hash_keeps_non_hash_lines():
    content = "line 1\nline 2\n"
    with tempfile.NamedTemporaryFile(mode='r+', delete=False, encoding='utf-8') as tmp:
        tmp.write(content)
        tmp_in = tmp.name
    with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as tmp:
        tmp_out = tmp.name

    try:
        OmimHelpers.remove_lines_starting_with_hash(tmp_in,tmp_out)
        with open(tmp_out, 'r', encoding='utf-8') as f:
            result = f.read()
        assert result == content
    finally:
        os.remove(tmp_in)
        os.remove(tmp_out)

def test_remove_lines_starting_with_hash_file_not_found(capsys):
    fake_filename = "non_existent_file.txt"
    OmimHelpers.remove_lines_starting_with_hash(fake_filename,"X")
    captured = capsys.readouterr()
    assert f"Error: File '{fake_filename}' not found." in captured.out
