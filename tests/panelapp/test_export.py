import csv
import os
import shutil
import sys
import tempfile

import pytest
from src.panelapp.files import Csv
from src.panelapp.genes import GeneDto
from src.panelapp.panels import PanelDto


@pytest.fixture
def temp_dir_fixture():
    temp_dir = tempfile.mkdtemp()
    yield temp_dir
    shutil.rmtree(temp_dir)  # Cleanup after tests


def test_panels_can_be_written_to_csv(temp_dir_fixture):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_panels_write.csv')
    panels = [
        PanelDto('id1', 'name1'),
        PanelDto('id2', 'name2'),
    ]

    # act
    Csv.write_panels(test_file, panels)

    # assert
    with open(test_file, 'r') as file:
        reader = csv.reader(file)
        header = next(reader)
        row1 = next(reader)
        row2 = next(reader)
        assert header == ['id', 'name']
        assert row1 == ['id1', 'name1']
        assert row2 == ['id2', 'name2']


def test_panels_can_be_written_to_csv_and_read_back(temp_dir_fixture):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_panels_write_read.csv')
    panels = [
        PanelDto('id1', 'name1'),
        PanelDto('id2', 'name2'),
    ]

    # act
    Csv.write_panels(test_file, panels)
    results = Csv.read_panels(test_file)
    print(results)
    
    # assert
    assert len(panels) == len(results)
    assert panels[0].id == results[0].id
    assert panels[0].name == results[0].name
    assert panels[1].id == results[1].id
    assert panels[1].name == results[1].name



def test_genes_can_be_written_to_csv_and_read_back(temp_dir_fixture):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_genes_write_read.csv')
    genes = [
        GeneDto('id1', 'name1', 'location1', 'mode1'),
        GeneDto('id2', 'name2', 'location2', 'mode2'),
    ]

    # act
    Csv.write_genes(test_file, genes)
    results = Csv.read_genes(test_file)
    print(results)
    
    # assert
    assert len(genes) == len(results)
    assert genes[0].id == results[0].id
    assert genes[0].name == results[0].name
    assert genes[0].location == results[0].location
    assert genes[0].mode == results[0].mode
    assert genes[1].id == results[1].id
    assert genes[1].name == results[1].name
    assert genes[1].location == results[1].location
    assert genes[1].mode == results[1].mode

def test_genes_can_be_written_to_csv(temp_dir_fixture):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_genes.csv')
    genes = [
        GeneDto('id1', 'name1', 'location1', 'mode1'),
        GeneDto('id2', 'name2', 'location2', 'mode2'),
    ]

    # act
    Csv.write_genes(test_file, genes)

    # assert
    with open(test_file, 'r') as file:
        reader = csv.reader(file)
        header = next(reader)
        row1 = next(reader)
        row2 = next(reader)
        assert header == ['id', 'name', 'location', 'mode']
        assert row1 == ['id1', 'name1', 'location1', 'mode1']
        assert row2 == ['id2', 'name2', 'location2', 'mode2']
