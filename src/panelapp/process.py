
from .genes.GeneDto import GeneDto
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

    def execute(self)-> list[GeneDto]:
        print("🔵 Starting panel processing...")

        panels = self.panel_api.fetch_panels()
        filtered_panels = self.filterPanels.filter(panels)
        print(f"🟢 Found {len(panels)} panels, {len(filtered_panels)} remain after filtering")

        results = []

        print("🔵 Starting gene processing...")
        for panel in filtered_panels:
            print(f"🔵 Processing panel: {panel.name} (ID: {panel.id})")
            genes = self.genes_api.fetch_genes(panel.id)
            filtered_genes = self.filterGenes.filter(genes)
            print(f"👉 Found {len(genes)} genes, {len(filtered_genes)} remain after after filtering")
            results.extend(filtered_genes)

        print("🟢 Processing complete")
        return results
