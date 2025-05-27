from panelapp.config import Config
from .panels import PanelFilter
from .panels.PanelApi import IPanelApi
from .genes.GeneDto import GeneDto
from .genes.GeneFilter import GeneFilter
from .genes.GeneApi import IGeneApi
from .results.ResultDto import ResultDto


class Process:
    def __init__(self, panel_api: IPanelApi, filterPanels: PanelFilter, genes_api: IGeneApi, filterGenes: GeneFilter):
        self.panel_api = panel_api
        self.filterPanels = filterPanels
        self.genes_api = genes_api
        self.filterGenes = filterGenes

    def execute(self) -> list[ResultDto]:
        print("🔵 Starting panel processing...")

        unfiltered_panels = self.panel_api.fetch_panels()
        filtered_panels = self.filterPanels.filter(unfiltered_panels)
        print(f"🟢 Found {len(unfiltered_panels)} panels, {len(filtered_panels)} remain after filtering")

        all_filtered_genes: list[GeneDto] = []

        print("🔵 Starting gene processing...")
        for panel in filtered_panels:
            print(f"🔵 Processing panel: {panel.name} (ID: {panel.id})")
            unfiltered_genes = self.genes_api.fetch_genes(panel.id)
            filtered_genes = self.filterGenes.filter(unfiltered_genes)
            print(f"👉 Found {len(unfiltered_genes)} genes, {len(filtered_genes)} remain after after filtering")
            all_filtered_genes.extend(filtered_genes)

        results = ResultDto.transform(filtered_panels, all_filtered_genes)
        
        ResultDto.write_to_csv(Config.OUTPUT_FILE_NAME, results)
        ResultDto.write_report(Config.REPORT_FILE_NAME, results)

        print("🟢 Processing complete")
        return results

