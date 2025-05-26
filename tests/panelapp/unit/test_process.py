import dataclasses
import json
from unittest.mock import create_autospec

from panelapp.genes.GeneApi import IGeneApi
from panelapp.panels.PanelApi import IPanelApi
from panelapp.panels.PanelFilter import PanelFilter
from panelapp.genes.GeneFilter import GeneFilter
from panelapp.process import Process


def setup_mocks(panel_dtos, gene_dtos):
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = panel_dtos

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = gene_dtos

    return mock_panel_api, mock_gene_api


def test_process_with_no_filters_passthrough(gene_builder, panel_builder):
    # This tests pure mocking passthrough, not actual filter logic
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = [panel_builder(id=1), panel_builder(id=2)]

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = [gene_builder(panel_id=1), gene_builder(panel_id=1)]

    mock_panel_filter = create_autospec(PanelFilter, instance=True)
    mock_panel_filter.filter.side_effect = lambda x: x

    mock_gene_filter = create_autospec(GeneFilter, instance=True)
    mock_gene_filter.filter.side_effect = lambda x: x

    process = Process(mock_panel_api, mock_panel_filter, mock_gene_api, mock_gene_filter)
    results = process.execute()

    assert len(results) == 1
    # debug
    for result in results:
        print(json.dumps(dataclasses.asdict(result), indent=2, default=str))

