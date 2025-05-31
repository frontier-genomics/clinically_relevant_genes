import csv
from datetime import datetime
import os
import shutil
import tempfile

import pytest
from app.panelapp.GeneDto import GeneDto
from app.panelapp.PanelDto import PanelDto


@pytest.fixture
def temp_dir_fixture():
    temp_dir = tempfile.mkdtemp()
    yield temp_dir
    shutil.rmtree(temp_dir)  # Cleanup after tests


def test_panels_can_be_written_to_a_file(temp_dir_fixture, panel_builder):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_panels_write.tsv')
    now1 = str(datetime.now())
    now2 = str(datetime.now())
    panels = [
        PanelDto(1, 'name1', 'x', '1', now1),
        PanelDto(2, 'name2', 'x', '1', now2),
    ]

    # act
    PanelDto.write_to_csv(test_file, panels)

    # assert
    with open(test_file, 'r') as file:
        reader = csv.reader(file, delimiter='\t')
        header = next(reader)
        row1 = next(reader)
        row2 = next(reader)
        assert header == ["id", "name", "status", "version", "version_created", "disease_group", "disease_sub_group"]
        assert row1 == ["1", 'name1', 'x', '1', now1, '', '']
        assert row2 == ["2", 'name2', 'x', '1', now2, '', '']


def test_panels_can_be_written_to_a_file_and_read_back(temp_dir_fixture):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_panels_write_read.tsv')
    panels = [
        PanelDto(1, 'name1', 'x', '1', str(datetime.now())),
        PanelDto(2, 'name2', 'x', '1', str(datetime.now())),
    ]

    # act
    PanelDto.write_to_csv(test_file, panels)
    results = PanelDto.read_from_csv(test_file)
    print(results)

    # assert
    assert len(panels) == len(results)
    assert panels[0].id == results[0].id
    assert panels[0].name == results[0].name
    assert panels[1].id == results[1].id
    assert panels[1].name == results[1].name


def test_genes_can_be_written_to_a_file_and_read_back(temp_dir_fixture):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_genes_write_read.tsv')
    genes = [
        GeneDto(1, 'hgnc_id_1', 'gene_symbol_1',
                'hgnc_symbol_1', 'ensemble_id_1', 'location_1', 'mode_1'),
        GeneDto(2, 'hgnc_id_2', 'gene_symbol_2',
                'hgnc_symbol_2', 'ensemble_id_2', 'location_2', 'mode_2'),
    ]

    # act
    GeneDto.write_to_csv(test_file, genes)
    results = GeneDto.read_from_csv(test_file)
    print(results)

    # assert
    assert len(genes) == len(results)
    assert genes[0].hgnc_id == results[0].hgnc_id
    assert genes[0].gene_symbol == results[0].gene_symbol
    assert genes[0].location == results[0].location
    assert genes[0].mode == results[0].mode
    assert genes[1].hgnc_id == results[1].hgnc_id
    assert genes[1].gene_symbol == results[1].gene_symbol
    assert genes[1].location == results[1].location
    assert genes[1].mode == results[1].mode


def test_genes_can_be_written_to_a_file(temp_dir_fixture):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_genes.tsv')
    genes = [
        GeneDto(1, 'hgnc_id_1', 'gene_symbol_1',
                'hgnc_symbol_1', 'ensembl_gene_id_1', 'location_1', 'mode_1'),
        GeneDto(2, 'hgnc_id_2', 'gene_symbol_2',
                'hgnc_symbol_2', 'ensembl_gene_id_2', 'location_2', 'mode_2'),
    ]

    # act
    GeneDto.write_to_csv(test_file, genes)

    # assert
    with open(test_file, 'r') as file:
        reader = csv.reader(file, delimiter='\t')
        header = next(reader)
        row1 = next(reader)
        row2 = next(reader)
        assert header == ['panel_id', 'hgnc_id', 'gene_symbol',
                          'hgnc_symbol', 'ensembl_gene_id', 'location', 'mode']
        assert row1 == ['1', 'hgnc_id_1', 'gene_symbol_1',
                        'hgnc_symbol_1', 'ensembl_gene_id_1', 'location_1', 'mode_1']
        assert row2 == ['2', 'hgnc_id_2', 'gene_symbol_2',
                        'hgnc_symbol_2', 'ensembl_gene_id_2', 'location_2', 'mode_2']
