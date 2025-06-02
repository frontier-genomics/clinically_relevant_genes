import logging
import os
from .config import Config
from .hgnc.HgncApi import HgncApi
from .omim.OmimTransformer import OmimTransformer
from .combined.CombinedDto import CombinedDto
from .panelapp.GeneApi import GeneApi
from .panelapp.GeneFilter import GeneFilter
from .panelapp.PanelApi import PanelApi
from .panelapp.PanelFilter import PanelFilter
from .panelapp.GenePanelsProcessor import GenePanelsProcessor
from .process import Process
log = logging.getLogger(__name__)

def main():
    log_level = os.environ.get("LOG_LEVEL", "INFO").upper()
    logging.basicConfig(level=getattr(logging, log_level))

    output_dir = "results"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    log.info("🔵 Initialising...")
    hgncApi = HgncApi()
    omimApi = OmimTransformer("files/omim_genemap2_march_2023.txt", f"{output_dir}/omim_processed.tsv")
    panelApi = PanelApi()
    genesApi = GeneApi()
    panelFilter = PanelFilter(Config.EXCLUDE_PANELS)
    geneFilter = GeneFilter(Config.EXCLUDE_GENES)
    genePanelProcessor = GenePanelsProcessor(panelApi, panelFilter, genesApi, geneFilter)
    process = Process(omimApi, hgncApi, genePanelProcessor)
    log.info("🟢 Initialisation complete.")

    log.info("🔵 Starting processing...")
    results = process.execute()
    CombinedDto.write_to_combined_file(f"{output_dir}/results.tsv", results)
    log.info(f"🟢 Processing complete.")


if __name__ == "__main__":
    main()
