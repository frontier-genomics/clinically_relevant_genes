import os
import tempfile
import pytest
from src.app.omim.OmimFile import OmimFile

def create_tsv_file(content: str):
    fd, path = tempfile.mkstemp(suffix=".tsv")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(content)
    return path

def test_read_tsv_reads_valid_file():
    tsv_content = (
        "mim_number\tapproved_gene_symbol\tentrez_gene_id\tensembl_gene_id\n"
        "123456\tGENE1\t111\tENSG000001\n"
        "234567\tGENE2\t222\tENSG000002\n"
    )
    path = create_tsv_file(tsv_content)
    items = OmimFile.read_tsv(path)
    os.remove(path)
    assert len(items) == 2
    assert items[0].mim_number == "123456"
    assert items[0].approved_gene_symbol == "GENE1"
    assert items[0].entrez_gene_id == "111"
    assert items[0].ensembl_gene_id == "ENSG000001"
    assert items[1].mim_number == "234567"
    assert items[1].approved_gene_symbol == "GENE2"
    assert items[1].entrez_gene_id == "222"
    assert items[1].ensembl_gene_id == "ENSG000002"

def test_read_throws_for_empty_file():
    tsv_content = "mim_number\tapproved_gene_symbol\tentrez_gene_id\tensembl_gene_id\n"
    path = create_tsv_file(tsv_content)
    try:
        with pytest.raises(ValueError) as excinfo:
            OmimFile.read_tsv(path)
        assert "no rows" in str(excinfo.value).lower()
    finally:
        os.remove(path)

def test_read_tsv_throws_for_missing_file():
    with pytest.raises(FileNotFoundError):
        OmimFile.read_tsv("nonexistent_file.tsv")

def test_read_tsv_throws_for_missing_fields():
    # Missing 'ensembl_gene_id' column
    tsv_content = (
        "mim_number\tapproved_gene_symbol\tentrez_gene_id\n"
        "123456\tGENE1\t111\n"
    )
    path = create_tsv_file(tsv_content)
    try:
        with pytest.raises(ValueError) as excinfo:
            OmimFile.read_tsv(path)
        assert "incorrect fields" in str(excinfo.value).lower()
    finally:
        os.remove(path)

def test_read_tsv_throws_for_extra_fields():
    # Extra column 'extra_col' should be ignored
    tsv_content = (
        "mim_number\tapproved_gene_symbol\tentrez_gene_id\tensembl_gene_id\textra_col\n"
        "123456\tGENE1\t111\tENSG000001\textra1\n"
    )
    path = create_tsv_file(tsv_content)
    try:
        with pytest.raises(ValueError) as excinfo:
            OmimFile.read_tsv(path)
        assert "incorrect fields" in str(excinfo.value).lower()
    finally:
        os.remove(path)

def test_read_tsv_throws_if_missing_values():
    # Some fields are empty
    tsv_content = (
        "mim_number\tapproved_gene_symbol\tentrez_gene_id\tensembl_gene_id\n"
        "\tGENE1\t\tENSG000001\n"
    )
    path = create_tsv_file(tsv_content)
    try:
        with pytest.raises(ValueError) as excinfo:
            OmimFile.read_tsv(path)
        assert "missing value for field" in str(excinfo.value).lower()
    finally:
        os.remove(path)
