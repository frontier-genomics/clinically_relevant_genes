import logging
import os
from app.common.config import Config
from .PanelFilter import PanelFilter
from .PanelApi import PanelApi
from .GeneDto import GeneDto
from .GeneFilter import GeneFilter
from .GeneApi import GeneApi
from .GenePanelsDto import GenePanelsDto, PanelDto
log = logging.getLogger(__name__)


class GenePanelsProcessor:

    def __init__(self, config: Config, panel_api: PanelApi, panel_filter: PanelFilter, gene_api: GeneApi, gene_filter: GeneFilter):
        self.config = config
        self.panel_api = panel_api
        self.panel_filter = panel_filter
        self.genes_api = gene_api
        self.gene_filter = gene_filter

    def process(self) -> list[GenePanelsDto]:
        all_panels = self.panel_api.fetch_panels()
        PanelDto.write_tsv(os.path.join(self.config.WORK_DIR, "panelapp_panels_all.tsv"), all_panels)
        
        filtered_panels = self.panel_filter.filter(all_panels)
        PanelDto.write_tsv(os.path.join(self.config.WORK_DIR, "panelapp_panels_filtered.tsv"), filtered_panels)
        log.debug(f"🟢 Found {len(all_panels)} panels, {len(filtered_panels)} remain after filtering")

        all_filtered_genes: list[GeneDto] = []

        for panel in filtered_panels:
            log.debug(f"🔵 Processing panel: {panel.name} (ID: {panel.id})")
            unfiltered_genes = self.genes_api.fetch_genes(panel.id)
            filtered_genes = self.gene_filter.filter(unfiltered_genes)
            
            GeneDto.write_tsv(os.path.join(self.config.WORK_DIR, f"panelapp_genes_for_panel_{panel.id}_unfiltered.tsv"), unfiltered_genes)
            GeneDto.write_tsv(os.path.join(self.config.WORK_DIR, f"panelapp_genes_for_panel_{panel.id}_filtered.tsv"), filtered_genes)
            
            log.debug(f"👉 Found {len(unfiltered_genes)} genes, {len(filtered_genes)} remain after after filtering")
            all_filtered_genes.extend(filtered_genes)

        GeneDto.write_tsv(os.path.join(self.config.WORK_DIR, "panelapp_genes_filtered.tsv"), all_filtered_genes)
        
        return GenePanelsDto.combine(filtered_panels, all_filtered_genes)
