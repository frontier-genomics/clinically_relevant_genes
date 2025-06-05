import logging
import os

import requests

from .HgncDto import HgncDto

log = logging.getLogger(__name__)


class HgncApi:
    @staticmethod
    def download() -> list[HgncDto]:
        url = "https://storage.googleapis.com/public-download-files/hgnc/tsv/tsv/hgnc_complete_set.txt"
        file = os.path.join(".cache", f"hgnc.tsv")
        if os.path.exists(file) and os.path.getsize(file) > 0:
            log.debug(f"Cache hit, using existing file: {file}")
        else:
            log.debug("Cache miss, downloading...")
            response = requests.get(url, timeout=60)
            response.raise_for_status()
            with open(file, "wb") as f:
                f.write(response.content)
            log.debug(f"Downloaded and saved to {file}")
        records = HgncDto.read_tsv(file)
        log.debug(f"Read {len(records)}")
        return records
