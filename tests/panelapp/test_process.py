from src.panelapp.panels import PanelDto, PanelFilter
from src.panelapp.genes import GeneDto, GeneFilter
from src.panelapp.process import Process


def test_process_with_no_filters():
    # arrange
    def getPanels():
        return [PanelDto(1, 'A'), PanelDto(2, 'B')]

    def getGenes(panelId):
        return [GeneDto(1, 'A', 'A', 'A'), GeneDto(2, 'B', 'B', 'B')]

    def getPanelFilter(panels):
        filter = PanelFilter([])
        return filter.filter(panels)

    def getGeneFilter(genes):
        filter = GeneFilter([])
        return filter.filter(genes)

    # act
    process = Process(getPanels, getPanelFilter, getGenes, getGeneFilter)
    results = process.execute()

    # assert
    assert len(results) == 4

def test_process_with_some_panels_filtered_out():
    # arrange
    def getPanels():
        return [PanelDto(1, 'A'), PanelDto(2, 'B')]

    def getGenes(panelId):
        return [GeneDto(1, 'A', 'A', 'A'), GeneDto(2, 'B', 'B', 'B')]

    def getPanelFilter(panels):
        filter = PanelFilter(['A']) # Filter out half of panels
        return filter.filter(panels)

    def getGeneFilter(genes):
        filter = GeneFilter([])
        return filter.filter(genes)

    # act
    process = Process(getPanels, getPanelFilter, getGenes, getGeneFilter)
    results = process.execute()

    # assert
    assert len(results) == 2


def test_process_with_all_panels_filtered_out():
    # arrange
    def getPanels():
        return [PanelDto(1, 'A'), PanelDto(2, 'B')]

    def getGenes(panelId):
        return [GeneDto(1, 'A', 'A', 'A'), GeneDto(2, 'B', 'B', 'B')]

    def getPanelFilter(panels):
        filter = PanelFilter(['A', 'B']) # Filter out all panels
        return filter.filter(panels)

    def getGeneFilter(genes):
        filter = GeneFilter([])
        return filter.filter(genes)

    # act
    process = Process(getPanels, getPanelFilter, getGenes, getGeneFilter)
    results = process.execute()

    # assert
    assert len(results) == 0


def test_process_with_some_genes_filtered_out():
    # arrange
    def getPanels():
        return [PanelDto(1, 'A'), PanelDto(2, 'B')]

    def getGenes(panelId):
        return [GeneDto(1, 'A', 'A', 'A'), GeneDto(2, 'B', 'B', 'B')]

    def getPanelFilter(panels):
        filter = PanelFilter([])
        return filter.filter(panels)

    def getGeneFilter(genes):
        filter = GeneFilter(['A']) # Filter out half of genes
        return filter.filter(genes)

    # act
    process = Process(getPanels, getPanelFilter, getGenes, getGeneFilter)
    results = process.execute()

    # assert
    assert len(results) == 2


def test_process_with_all_genes_filtered_out():
    # arrange
    def getPanels():
        return [PanelDto(1, 'A'), PanelDto(2, 'B')]

    def getGenes(panelId):
        return [GeneDto(1, 'A', 'A', 'A'), GeneDto(2, 'B', 'B', 'B')]

    def getPanelFilter(panels):
        filter = PanelFilter([])
        return filter.filter(panels)

    def getGeneFilter(genes):
        filter = GeneFilter(['A','B']) # Filter out all genes
        return filter.filter(genes)

    # act
    process = Process(getPanels, getPanelFilter, getGenes, getGeneFilter)
    results = process.execute()

    # assert
    assert len(results) == 0

