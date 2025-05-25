import dataclasses
import json
from pathlib import Path
from unittest.mock import patch, Mock

from panelapp.genes.GeneApi import GeneApi


def load_json(filename: str) -> dict:
    base_path = Path(__file__).parent  # directory where the test file lives
    file_path = base_path / filename
    with open(file_path, 'r') as f:
        return json.load(f)


@patch("panelapp.genes.GeneApi.requests.get")
def test_fetch_panels_maps_json_to_dto(mock_get):
    # Load test JSON from file
    fake_json = load_json("test_gene_api.json")

    # Setup the mock response
    mock_response = Mock()
    mock_response.json.return_value = fake_json
    mock_get.return_value = mock_response

    # Instantiate the API and fetch panels
    api = GeneApi()
    genes = api.fetch_genes(1)

    # 🔵 Print all DTOs for manual inspection
    for gene in genes:
        print(json.dumps(dataclasses.asdict(gene), indent=2, default=str))

    # Assertions
    assert len(genes) == 1
    gene = genes[0]
    assert gene.panel_id == 1207
    assert gene.hgnc_id == "HGNC:4982"
    assert gene.gene_symbol == "HMBS"
    assert gene.hgnc_symbol == "HMBS"
    assert gene.ensembl_gene_id =="ENSG00000256269"
    assert gene.location == "11:119084866-119093549"
    assert gene.mode == "MONOALLELIC, autosomal or pseudoautosomal, imprinted status unknown"
