from datetime import datetime
import random
from typing import Any, Optional
from panelapp.genes.GeneApi import IGeneApi
from panelapp.genes.GeneDto import GeneDto
from panelapp.panels.PanelApi import IPanelApi
from panelapp.panels.PanelDto import PanelDto
from panelapp.panels.PanelFilter import PanelFilter
from panelapp.genes.GeneFilter import GeneFilter
from panelapp.process import Process
from unittest.mock import create_autospec


def test_process_with_no_filters(gene_dto_factory, panel_dto_factory):
    # arrange
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = [ panel_dto_factory(), panel_dto_factory()]

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = [ gene_dto_factory(), gene_dto_factory()]

    mock_panel_filter = create_autospec(PanelFilter, instance=True)
    mock_panel_filter.filter.side_effect = lambda x: x

    mock_gene_filter = create_autospec(GeneFilter, instance=True)
    mock_gene_filter.filter.side_effect = lambda x: x

    # act
    process = Process(mock_panel_api, mock_panel_filter,
                      mock_gene_api, mock_gene_filter)
    results = process.execute()

    # assert
    assert len(results) == 4

def test_process_with_some_panels_filtered_out(gene_dto_factory, panel_dto_factory):
    # arrange
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = [panel_dto_factory(name="A"), panel_dto_factory(name="B")]

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = [gene_dto_factory(mode='A'), gene_dto_factory(mode='B')]

    panel_filter = PanelFilter(['A'])  # Filter out half of panels
    gene_filter = GeneFilter([])  # No gene filtering

    # act
    process = Process(mock_panel_api, panel_filter, mock_gene_api, gene_filter)
    results = process.execute()

    # assert
    assert len(results) == 2


def test_process_with_all_panels_filtered_out(gene_dto_factory, panel_dto_factory):
    # arrange
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = [panel_dto_factory(name="A"), panel_dto_factory(name="B")]

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = [gene_dto_factory(mode='A'), gene_dto_factory(mode='B')]

    panel_filter = PanelFilter(['A', 'B'])  # Filter out all panels
    gene_filter = GeneFilter([])  # No gene filtering

    # act
    process = Process(mock_panel_api, panel_filter, mock_gene_api, gene_filter)
    results = process.execute()

    # assert
    assert len(results) == 0


def test_process_with_some_genes_filtered_out(gene_dto_factory, panel_dto_factory):
    # arrange
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = [panel_dto_factory(name="A"), panel_dto_factory(name="B")]

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = [gene_dto_factory(mode='A'), gene_dto_factory(mode='B')]

    panel_filter = PanelFilter([])
    gene_filter = GeneFilter(['A'])  # Filter out half of genes

    # act
    process = Process(mock_panel_api, panel_filter, mock_gene_api, gene_filter)
    results = process.execute()

    # assert
    assert len(results) == 2


def test_process_with_all_genes_filtered_out(gene_dto_factory, panel_dto_factory):
    # arrange
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = [panel_dto_factory(name="A"), panel_dto_factory(name="B")]

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = [gene_dto_factory(mode='A'), gene_dto_factory(mode='B')]

    panel_filter = PanelFilter([])
    gene_filter = GeneFilter(['A', 'B'])

    # act
    process = Process(mock_panel_api, panel_filter, mock_gene_api, gene_filter)
    results = process.execute()

    # assert
    assert len(results) == 0
