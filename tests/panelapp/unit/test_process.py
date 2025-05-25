import pytest
from unittest.mock import create_autospec

from panelapp.genes.GeneApi import IGeneApi
from panelapp.genes.GeneDto import GeneDto
from panelapp.panels.PanelApi import IPanelApi
from panelapp.panels.PanelDto import PanelDto
from panelapp.panels.PanelFilter import PanelFilter
from panelapp.genes.GeneFilter import GeneFilter
from panelapp.process import Process


def setup_mocks(panel_dtos, gene_dtos):
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = panel_dtos

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = gene_dtos

    return mock_panel_api, mock_gene_api


@pytest.mark.parametrize("panel_names, gene_modes, panel_filter_names, gene_filter_modes, expected_result_len", [
    (["A", "B"], ["A", "B"], [], [], 4),           # No filtering
    (["A", "B"], ["A", "B"], ["A"], [], 2),        # Some panels filtered out
    (["A", "B"], ["A", "B"], ["A", "B"], [], 0),   # All panels filtered out
    (["A", "B"], ["A", "B"], [], ["A"], 2),        # Some genes filtered out
    (["A", "B"], ["A", "B"], [], ["A", "B"], 0),   # All genes filtered out
])
def test_process_filtered(panel_dto_factory, gene_dto_factory, panel_names, gene_modes, panel_filter_names, gene_filter_modes, expected_result_len):
    panels = [panel_dto_factory(name=name) for name in panel_names]
    genes = [gene_dto_factory(mode=mode) for mode in gene_modes]
    
    mock_panel_api, mock_gene_api = setup_mocks(panels, genes)

    panel_filter = PanelFilter(panel_filter_names)
    gene_filter = GeneFilter(gene_filter_modes)

    process = Process(mock_panel_api, panel_filter, mock_gene_api, gene_filter)
    results = process.execute()

    assert len(results) == expected_result_len


def test_process_with_no_filters_passthrough(gene_dto_factory, panel_dto_factory):
    # This tests pure mocking passthrough, not actual filter logic
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = [
        panel_dto_factory(), panel_dto_factory()]

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = [
        gene_dto_factory(), gene_dto_factory()]

    mock_panel_filter = create_autospec(PanelFilter, instance=True)
    mock_panel_filter.filter.side_effect = lambda x: x

    mock_gene_filter = create_autospec(GeneFilter, instance=True)
    mock_gene_filter.filter.side_effect = lambda x: x

    process = Process(mock_panel_api, mock_panel_filter,
                      mock_gene_api, mock_gene_filter)
    results = process.execute()

    assert len(results) == 4
