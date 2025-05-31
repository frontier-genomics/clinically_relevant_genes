import logging
from app.config import Config
from app.hgnc.HgncApi import HgncApi
from app.omim.OmimApi import OmimApi
from .panelapp.PanelFilter import PanelFilter
from .panelapp.PanelApi import IPanelApi
from .panelapp.GeneDto import GeneDto
from .panelapp.GeneFilter import GeneFilter
from .panelapp.GeneApi import IGeneApi
from .panelapp.GenePanelsDto import GenePanelsDto
log = logging.getLogger(__name__)

class Process:
    def __init__(self, omimApi: OmimApi, hgnc_api: HgncApi,  panel_api: IPanelApi, filterPanels: PanelFilter, genes_api: IGeneApi, filterGenes: GeneFilter):
        self.panel_api = panel_api
        self.filterPanels = filterPanels
        self.genes_api = genes_api
        self.filterGenes = filterGenes
        self.hgnc_api = hgnc_api
        self.omim_api = omimApi

    def execute(self):

        omim_records = self.omim_api.download()
        hgnc_records = self.hgnc_api.download()        
        gene_panels = self.process_panelapp()


    def process_panelapp(self)-> list[GenePanelsDto]:
        unfiltered_panels = self.panel_api.fetch_panels()
        filtered_panels = self.filterPanels.filter(unfiltered_panels)
        log.info(f"🟢 Found {len(unfiltered_panels)} panels, {len(filtered_panels)} remain after filtering")

        all_filtered_genes: list[GeneDto] = []

        for panel in filtered_panels:
            log.debug(f"🔵 Processing panel: {panel.name} (ID: {panel.id})")
            unfiltered_genes = self.genes_api.fetch_genes(panel.id)
            filtered_genes = self.filterGenes.filter(unfiltered_genes)
            log.debug(f"👉 Found {len(unfiltered_genes)} genes, {len(filtered_genes)} remain after after filtering")
            all_filtered_genes.extend(filtered_genes)

        log.info(f"🟢 Found {len(all_filtered_genes)} genes after filtering across all panels")

        return GenePanelsDto.combine(filtered_panels, all_filtered_genes)
