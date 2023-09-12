import csv
import os
import shutil
import tempfile

import pytest
from src.panelapp.export import GeneCsvWriter
from src.panelapp.genes import GeneDto

@pytest.fixture
def temp_dir_fixture():
    temp_dir = tempfile.mkdtemp()
    yield temp_dir
    shutil.rmtree(temp_dir)  # Cleanup after tests

def test_genes_can_be_written_to_csv(temp_dir_fixture):
    # arrange
    test_file = os.path.join(temp_dir_fixture, 'test_genes.csv')
    genes = [
        GeneDto('id1','name1','location1','mode1'),
        GeneDto('id2','name2','location2','mode2'),
        ]
    writer = GeneCsvWriter(test_file)

    # act
    writer.write_genes(genes)
    
    # assert
    with open(test_file, 'r') as file:
            reader = csv.reader(file)
            header = next(reader)
            row1 = next(reader)
            row2 = next(reader)
            assert header == ['id', 'name', 'location', 'mode']
            assert row1 ==  ['id1', 'name1','location1', 'mode1']
            assert row2 ==  ['id2', 'name2','location2', 'mode2']
 
