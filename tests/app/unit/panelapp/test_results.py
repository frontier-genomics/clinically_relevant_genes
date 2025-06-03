import dataclasses
import json
from app.common.config import Config
from app.panelapp.GenePanelsDto import GenePanelsDto

def test_validate_duplicates(result_builder):
    results = [
        result_builder(hgnc_id="1"),
        result_builder(hgnc_id="1")
    ]
    duplicates = GenePanelsDto.get_duplicates(results)
    assert len(duplicates) == 1
    assert duplicates[0] == "1"

def test_validate_unique(result_builder):
    results = [
        result_builder(hgnc_id="1"),
        result_builder(hgnc_id="2")
    ]
    duplicates = GenePanelsDto.get_duplicates(results)
    assert len(duplicates) == 0

def test_transform(gene_builder, panel_builder):
    # arrange
    panels = [
        panel_builder(id=1),
        panel_builder(id=2),
        panel_builder(id=3),
        panel_builder(id=4),  # unrelated to any genes
    ]

    genes = [
        gene_builder(panel_id=1, hgnc_id="HGNC_ID:0001", hgnc_symbol="HGNC_SYMBOL:0001", ensembl_gene_id="E_1", gene_symbol="GENE_A"),
        # the next two genes are the same (because they share the same hgnc_id, hgnc_symbol and ensembl_gene_id)
        # but they related to two different panels (panels 2 and 3)
        gene_builder(panel_id=2, hgnc_id="HGNC_ID:0002", hgnc_symbol="HGNC_SYMBOL:0002", ensembl_gene_id="E_2", gene_symbol="GENE_B"),
        gene_builder(panel_id=3, hgnc_id="HGNC_ID:0002", hgnc_symbol="HGNC_SYMBOL:0002", ensembl_gene_id="E_2", gene_symbol="GENE_B"),
    ]

    # act
    results = GenePanelsDto.combine(panels, genes)
    
    # debug
    for result in results:
        print(json.dumps(dataclasses.asdict(result), indent=2, default=str))

    # assert
    expected = {
        ("HGNC_ID:0001", "E_1", "HGNC_SYMBOL:0001"): ("1", "GENE_A"),
        ("HGNC_ID:0002", "E_2", "HGNC_SYMBOL:0002"): ("2;3", "GENE_B"),
    }    
    assert len(results) == len(expected)
    for result in results:
        key = (result.hgnc_id, result.ensembl_gene_id, result.hgnc_symbol)
        assert key in expected
        expected_panels, expected_gene_symbol = expected[key]
        assert result.panels == expected_panels
        assert result.gene_symbol == expected_gene_symbol
        assert result.confidence_level == Config.CONFIDENCE_LEVEL


def test_transform_with_different_gene_symbols(gene_builder, panel_builder):
    # Arrange
    panels = [
        panel_builder(id=1),
        panel_builder(id=2),
        panel_builder(id=3),
        panel_builder(id=4),  # unrelated
    ]

    genes = [
        gene_builder(panel_id=1, hgnc_id="HGNC_ID:0001", hgnc_symbol="HGNC_SYMBOL:0001", ensembl_gene_id="E_1", gene_symbol="GENE_A"),
        # the next two genes are the same (because they share the same hgnc_id, hgnc_symbol and ensembl_gene_id)
        gene_builder(panel_id=2, hgnc_id="HGNC_ID:0002", hgnc_symbol="HGNC_SYMBOL:0002", ensembl_gene_id="E_2", gene_symbol="GENE_C"),
        # But this one has a different gene_symbol
        # it will be chosesn as the representative for the gene because it is the first alphabetically
        gene_builder(panel_id=3, hgnc_id="HGNC_ID:0002", hgnc_symbol="HGNC_SYMBOL:0002", ensembl_gene_id="E_2", gene_symbol="GENE_B"),
    ]

    # Act
    results = GenePanelsDto.combine(panels, genes)

    # Optional debug log.debug
    for result in results:
        print(json.dumps(dataclasses.asdict(result), indent=2, default=str))

    # Assert
    expected = {
        ("HGNC_ID:0001", "E_1", "HGNC_SYMBOL:0001"): ("1", "GENE_A"),
        ("HGNC_ID:0002", "E_2", "HGNC_SYMBOL:0002"): ("2;3", "GENE_B"),
    }
    assert len(results) == len(expected)
    for result in results:
        key = (result.hgnc_id, result.ensembl_gene_id, result.hgnc_symbol)
        assert key in expected
        expected_panels, expected_gene_symbol = expected[key]
        assert result.panels == expected_panels
        assert result.gene_symbol == expected_gene_symbol
        assert result.confidence_level == Config.CONFIDENCE_LEVEL