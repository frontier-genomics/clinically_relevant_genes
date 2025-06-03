import logging
import os
from app.combined.CombinedDto import CombinedDto, GenePanelsDto
from app.common.config import Config
from app.hgnc.HgncApi import HgncApi
from app.hgnc.HgncDto import HgncDto
from app.omim.OmimDto import OmimDto
from app.omim.OmimApi import OmimApi
from app.panelapp.GenePanelsProcessor import GenePanelsProcessor
log = logging.getLogger(__name__)

class Process:
    def __init__(self, config: Config, omim_api: OmimApi, hgnc_api: HgncApi, gene_panels_processor: GenePanelsProcessor):
        self.config = config
        self.hgnc_api = hgnc_api
        self.imim_transformer = omim_api
        self.gene_panels_processor = gene_panels_processor

    def execute(self)-> list[CombinedDto]:
        hgnc_records = self.hgnc_api.download()
        HgncDto.write_to_file(os.path.join(self.config.WORK_DIR, "hgnc.tsv"),hgnc_records)
        
        omim_records = self.imim_transformer.transform()
        OmimDto.write_to_file(os.path.join(self.config.WORK_DIR, "omim.tsv"), omim_records)

        gene_panels = self.gene_panels_processor.process()
        GenePanelsDto.write_to_file(os.path.join(self.config.WORK_DIR, "panelapp_gene_panels_combined.csv"), gene_panels)
        
        log.info(f"🟢 Found {len(hgnc_records)} HGNC records, {len(omim_records)} OMIM records, and {len(gene_panels)} gene panels")
        
        combined_records = CombinedDto.combine(hgnc_records, omim_records, gene_panels)
        CombinedDto.write_to_combined_file(os.path.join(self.config.WORK_DIR, "combined_hgnc_omim_panelapp.tsv"), combined_records)
        
        log.info(f"🔵 Combined records: {len(combined_records)}")
        return combined_records
