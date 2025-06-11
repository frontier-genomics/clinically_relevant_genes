import logging
import os

from .combined.CombinedDto import CombinedDto
from .common.config import Config
from .hgnc.HgncApi import HgncApi
from .omim.OmimApi import OmimApi
from .panelapp.GeneApi import GeneApi
from .panelapp.GeneFilter import GeneFilter
from .panelapp.GenePanelsProcessor import GenePanelsProcessor
from .panelapp.PanelApi import PanelApi
from .panelapp.PanelFilter import PanelFilter
from .process import Process

log = logging.getLogger(__name__)


def main():
    log.info("🔵 Initialising...")
    config = Config()
    os.makedirs(config.WORK_DIR, exist_ok=True)
    os.makedirs(config.RESULTS_DIR, exist_ok=True)

    log_level = os.environ.get("LOG_LEVEL", "INFO").upper()
    logging.basicConfig(
        level=getattr(logging, log_level),
        format="%(asctime)s - %(levelname)s - %(module)s - %(message)s",
        handlers=[
            logging.FileHandler(os.path.join(config.RESULTS_DIR, "log.txt"), mode='w'),
            logging.StreamHandler()  # This sends logs to the console
        ]
    )

    hgnc_api = HgncApi()
    omim_api = OmimApi(config, "files/omim_genemap2_march_2023.txt")
    panel_api = PanelApi()
    gene_api = GeneApi()
    panel_filter = PanelFilter(Config.EXCLUDE_PANELS)
    gene_filter = GeneFilter(Config.EXCLUDE_GENES)
    gene_panel_processor = GenePanelsProcessor(config, panel_api, panel_filter, gene_api, gene_filter)
    process = Process(config, omim_api, hgnc_api, gene_panel_processor)
    log.info("🟢 Initialisation complete.")

    log.info("🔵 Starting processing...")
    results = process.execute()
    CombinedDto.write_to_combined_file(os.path.join(config.RESULTS_DIR, "results.tsv"), results)
    log.info("🟢 Processing complete.")


if __name__ == "__main__":
    main()
