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
    hgnc_api = HgncApi()
    omim_api = OmimTransformer("files/omim_genemap2_march_2023.txt", f"{output_dir}/omim_processed.tsv")
    panel_api = PanelApi()
    gene_api = GeneApi()
    panel_filter = PanelFilter(Config.EXCLUDE_PANELS)
    gene_filter = GeneFilter(Config.EXCLUDE_GENES)
    gene_panel_processor = GenePanelsProcessor(panel_api, panel_filter, gene_api, gene_filter)
    process = Process(omim_api, hgnc_api, gene_panel_processor)
    log.info("🟢 Initialisation complete.")

    log.info("🔵 Starting processing...")
    results = process.execute(output_dir)
    CombinedDto.write_to_combined_file(f"{output_dir}/results.tsv", results)
    log.info("🟢 Processing complete.")


if __name__ == "__main__":
    main()
