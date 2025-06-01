import logging
from .PanelFilter import PanelFilter
from .PanelApi import IPanelApi, PanelApi
from .GeneDto import GeneDto
from .GeneFilter import GeneFilter
from .GeneApi import GeneApi, IGeneApi
from .GenePanelsDto import GenePanelsDto
log = logging.getLogger(__name__)

class GenePanelsProcessor:

    def __init__(self, panel_api: PanelApi, filterPanels: PanelFilter, genes_api: GeneApi, filterGenes: GeneFilter):
        self.panel_api = panel_api
        self.filterPanels = filterPanels
        self.genes_api = genes_api
        self.filterGenes = filterGenes

    def process(self) -> list[GenePanelsDto]:
        unfiltered_panels = self.panel_api.fetch_panels()
        filtered_panels = self.filterPanels.filter(unfiltered_panels)
        log.debug(f"🟢 Found {len(unfiltered_panels)} panels, {len(filtered_panels)} remain after filtering")

        all_filtered_genes: list[GeneDto] = []

        for panel in filtered_panels:
            log.debug(f"🔵 Processing panel: {panel.name} (ID: {panel.id})")
            unfiltered_genes = self.genes_api.fetch_genes(panel.id)
            filtered_genes = self.filterGenes.filter(unfiltered_genes)
            log.debug(f"👉 Found {len(unfiltered_genes)} genes, {len(filtered_genes)} remain after after filtering")
            all_filtered_genes.extend(filtered_genes)

        return GenePanelsDto.combine(filtered_panels, all_filtered_genes)
