import logging
import os
from app.hgnc.HgncApi import HgncApi
from app.combined.CombinedDto import CombinedDto
from app.omim.OmimTransformer import OmimTransformer
from app.panelapp.GenePanelsProcessor import GenePanelsProcessor

from .config import Config
from .panelapp.GeneApi import GeneApi
from .panelapp.GeneFilter import GeneFilter
from .panelapp.PanelApi import PanelApi
from .panelapp.PanelFilter import PanelFilter
from .process import Process
log = logging.getLogger(__name__)

def main():
    log_level = os.environ.get("LOG_LEVEL", "INFO").upper()
    logging.basicConfig(level=getattr(logging, log_level))
    log.info("Initializing APIs and filters...")

    hgncApi = HgncApi()
    
    omimApi = OmimTransformer(".files/omim_unprocessed.tsv", "results/omim_processed.tsv")
    
    panelApi = PanelApi()
    genesApi = GeneApi()
    panelFilter = PanelFilter(Config.EXCLUDE_PANELS)
    geneFilter = GeneFilter(Config.EXCLUDE_GENES)
    genePanelProcessor = GenePanelsProcessor(panelApi, panelFilter, genesApi, geneFilter)
    
    log.info("Starting processing...")
    process = Process (omimApi, hgncApi, genePanelProcessor)
    results = process.execute()
    log.info(f"Processing complete.")
    
    CombinedDto.write_to_combined_file("results/output.tsv", results)


if __name__ == "__main__":
    main()