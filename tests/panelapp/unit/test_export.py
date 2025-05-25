import csv
from datetime import datetime
import os
import shutil
import tempfile

import pytest
from panelapp.files import Files
from panelapp.genes.GeneDto import GeneDto
from panelapp.panels.PanelDto import PanelDto


@pytest.fixture
def temp_dir_fixture():
    temp_dir = tempfile.mkdtemp()
    yield temp_dir
    shutil.rmtree(temp_dir)  # Cleanup after tests


def test_panels_can_be_written_to_a_file(temp_dir_fixture):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_panels_write.tsv')
    now1= datetime.now()
    now2 = datetime.now()
    panels = [
        PanelDto('id1', 'name1','x','1',now1),
        PanelDto('id2', 'name2','x','1',now2),
    ] # act
    Files.write_panels(test_file, panels)

    # assert
    with open(test_file, 'r') as file:
        reader = csv.reader(file, delimiter='\t')
        header = next(reader)
        row1 = next(reader)
        row2 = next(reader)
        assert header == ["id", "name", "status", "version", "date", "disease_group", "disease_sub_group"]
        assert row1 == ['id1', 'name1', 'x', '1', now1.isoformat(), '', '']
        assert row2 == ['id2', 'name2', 'x', '1', now2.isoformat(), '', '']


def test_panels_can_be_written_to_a_file_and_read_back(temp_dir_fixture):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_panels_write_read.tsv')
    panels = [
        PanelDto('id1', 'name1','x','1',datetime.now()),
        PanelDto('id2', 'name2','x','1',datetime.now()),
    ]

    # act
    Files.write_panels(test_file, panels)
    results = Files.read_panels(test_file)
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
        GeneDto('id1', 'name1', 'location1', 'mode1'),
        GeneDto('id2', 'name2', 'location2', 'mode2'),
    ]

    # act
    Files.write_genes(test_file, genes)
    results = Files.read_genes(test_file)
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

def test_genes_can_be_written_to_a_file(temp_dir_fixture):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_genes.tsv')
    genes = [
        GeneDto('id1', 'name1', 'location1', 'mode1'),
        GeneDto('id2', 'name2', 'location2', 'mode2'),
    ]

    # act
    Files.write_genes(test_file, genes)

    # assert
    with open(test_file, 'r') as file:
        reader = csv.reader(file, delimiter='\t')
        header = next(reader)
        row1 = next(reader)
        row2 = next(reader)
        assert header == ['id', 'name', 'location', 'mode']
        assert row1 == ['id1', 'name1', 'location1', 'mode1']
        assert row2 == ['id2', 'name2', 'location2', 'mode2']


def test_distinct_genes_can_be_written_to_a_file(temp_dir_fixture):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_distinct_genes.tsv')
    genes = ['a', 'b', 'c']

    # act
    Files.write_distinct_genes(test_file, genes)

    # assert
    with open(test_file, 'r') as file:
        reader = csv.reader(file, delimiter='\t')
        header = next(reader)
        row1 = next(reader)
        row2 = next(reader)
        row3 = next(reader)
        assert header == ['name']
        assert row1 == ['a']
        assert row2 == ['b']
        assert row3 == ['c']
