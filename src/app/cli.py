import logging
import os
from app.hgnc.HgncApi import HgncApi
from app.omim.OmimApi import OmimApi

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
    omimApi = OmimApi()
    panelApi = PanelApi()
    genesApi = GeneApi()
    panelFilter = PanelFilter(Config.EXCLUDE_PANELS)
    geneFilter = GeneFilter(Config.EXCLUDE_GENES)
    
    log.info("Starting processing...")
    process = Process (omimApi, hgncApi, panelApi, panelFilter, genesApi, geneFilter)
    process.execute()
    log.info(f"Processing complete.")

if __name__ == "__main__":
    main()