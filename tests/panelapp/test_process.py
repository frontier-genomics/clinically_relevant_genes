from panelapp.genes.GeneApi import IGeneApi
from panelapp.genes.GeneDto import GeneDto
from panelapp.panels.PanelApi import IPanelApi
from panelapp.panels.PanelDto import PanelDto
from panelapp.panels.PanelFilter import PanelFilter
from panelapp.genes.GeneFilter import GeneFilter
from panelapp.process import Process
from unittest.mock import create_autospec


def test_process_with_no_filters():
    # arrange
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = [PanelDto(id=1, name='A'), PanelDto(id=2, name='B')]

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = [GeneDto(1, 'A', 'A', 'A'), GeneDto(2, 'B', 'B', 'B')]

    def getPanelFilter(panels):
        filter = PanelFilter([])
        return filter.filter(panels)

    def getGeneFilter(genes):
        filter = GeneFilter([])
        return filter.filter(genes)

    # act
    process = Process(mock_panel_api, getPanelFilter, mock_gene_api, getGeneFilter)
    results = process.execute()

    # assert
    assert len(results) == 4


def test_process_with_some_panels_filtered_out():
    # arrange
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = [PanelDto(id=1, name='A'), PanelDto(id=2, name='B')]

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = [GeneDto(1, 'A', 'A', 'A'), GeneDto(2, 'B', 'B', 'B')]

    def getPanelFilter(panels):
        filter = PanelFilter(['A'])  # Filter out half of panels
        return filter.filter(panels)

    def getGeneFilter(genes):
        filter = GeneFilter([])
        return filter.filter(genes)

    # act
    process = Process(mock_panel_api, getPanelFilter, mock_gene_api, getGeneFilter)
    results = process.execute()

    # assert
    assert len(results) == 2


def test_process_with_all_panels_filtered_out():
    # arrange
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = [PanelDto(id=1, name='A'), PanelDto(id=2, name='B')]

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = [GeneDto(1, 'A', 'A', 'A'), GeneDto(2, 'B', 'B', 'B')]

    def getPanelFilter(panels):
        filter = PanelFilter(['A', 'B'])  # Filter out all panels
        return filter.filter(panels)

    def getGeneFilter(genes):
        filter = GeneFilter([])
        return filter.filter(genes)

    # act
    process = Process(mock_panel_api, getPanelFilter, mock_gene_api, getGeneFilter)
    results = process.execute()

    # assert
    assert len(results) == 0


def test_process_with_some_genes_filtered_out():
    # arrange
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = [PanelDto(id=1, name='A'), PanelDto(id=2, name='B')]

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = [GeneDto(1, 'A', 'A', 'A'), GeneDto(2, 'B', 'B', 'B')]

    def getPanelFilter(panels):
        filter = PanelFilter([])
        return filter.filter(panels)

    def getGeneFilter(genes):
        filter = GeneFilter(['A'])  # Filter out half of genes
        return filter.filter(genes)

    # act
    process = Process(mock_panel_api, getPanelFilter, mock_gene_api, getGeneFilter)
    results = process.execute()

    # assert
    assert len(results) == 2


def test_process_with_all_genes_filtered_out():
    # arrange
    mock_panel_api = create_autospec(IPanelApi, instance=True)
    mock_panel_api.fetch_panels.return_value = [PanelDto(id=1, name='A'), PanelDto(id=2, name='B')]

    mock_gene_api = create_autospec(IGeneApi, instance=True)
    mock_gene_api.fetch_genes.return_value = [GeneDto(1, 'A', 'A', 'A'), GeneDto(2, 'B', 'B', 'B')]

    def getPanelFilter(panels):
        filter = PanelFilter([])
        return filter.filter(panels)

    def getGeneFilter(genes):
        filter = GeneFilter(['A', 'B'])  # Filter out all genes
        return filter.filter(genes)

    # act
    process = Process(mock_panel_api, getPanelFilter, mock_gene_api, getGeneFilter)
    results = process.execute()

    # assert
    assert len(results) == 0
