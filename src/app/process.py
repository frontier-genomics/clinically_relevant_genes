import logging
from app.hgnc.HgncApi import HgncApi
from app.combined.CombinedDto import CombinedDto
from app.omim.OmimTransformer import OmimTransformer
from app.panelapp.GenePanelsProcessor import GenePanelsProcessor
log = logging.getLogger(__name__)

class Process:
    def __init__(self,omim_transformer: OmimTransformer, hgnc_api: HgncApi, gene_panels_processor: GenePanelsProcessor):
        self.hgnc_api = hgnc_api
        self.imim_transformer = omim_transformer
        self.gene_panels_processor = gene_panels_processor

    def execute(self, outdir:str)-> list[CombinedDto]:
        hgnc_records = self.hgnc_api.download()
        omim_records = self.imim_transformer.transform()
        gene_panels = self.gene_panels_processor.process()

        log.info(f"🟢 Found {len(hgnc_records)} HGNC records, {len(omim_records)} OMIM records, and {len(gene_panels)} gene panels")
        combined_records = CombinedDto.combine(hgnc_records, omim_records, gene_panels)
        log.info(f"🔵 Combined records: {len(combined_records)}")
        return combined_records
