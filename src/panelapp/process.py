
from .genes.GeneFilter import GeneFilter
from .genes.GeneApi import IGeneApi
from .panels import PanelFilter
from .panels.PanelApi import IPanelApi


class Process:
    def __init__(self, panel_api: IPanelApi, filterPanels:PanelFilter, genes_api:IGeneApi, filterGenes:GeneFilter):
        self.panel_api = panel_api
        self.filterPanels = filterPanels
        self.genes_api = genes_api
        self.filterGenes = filterGenes

    def execute(self):

        panels = self.panel_api.fetch_panels()

        print(f"Found {len(panels)} panels (before filtering)")
        panels = self.filterPanels(panels)
        print(f"Found {len(panels)} panels (after filtering)")

        results = []

        for panel in panels:
            genes = self.genes_api.fetch_genes(panel.id)

            print(f"Found {len(genes)} genes (before filtering)")
            genes = self.filterGenes(genes)
            print(f"Found {len(genes)} genes (after filtering)")

            results.extend(genes)

        return results
