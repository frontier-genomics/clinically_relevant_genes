import json
import logging
import os
from datetime import datetime

import requests

from app.common.config import Config
from .GeneDto import GeneDto

log = logging.getLogger(__name__)


class GeneApi:
    def __init__(self):
        self.cache_dir = ".cache/genes"
        os.makedirs(self.cache_dir, exist_ok=True)

    def fetch_genes(self, panelId: int) -> list[GeneDto]:
        cache_file = self.__get_cache_file(panelId)

        if not self.__is_cached(cache_file):
            log.debug(f"🔵 Cache miss for gene api (panel {panelId})")
            data = self.__get_from_api(panelId)
            self.__write_to_cache(cache_file, data)
        else:
            log.debug(f"🟢 Cache hit for gene apis (panel {panelId})")

        raw_results = self.__read_from_cache(cache_file)
        return [GeneDto.read_from_json(item) for item in raw_results]

    def __get_from_api(self, panelId: int) -> list[dict]:
        uri = f"{Config.BASE_URL}/api/v1/panels/{panelId}/genes/?confidence_level={Config.CONFIDENCE_LEVEL}"
        results = []

        while uri:
            log.debug(f"Calling {uri}")
            response = requests.get(uri)
            response.raise_for_status()
            json_data = response.json()
            page_results = json_data.get("results", [])
            log.debug(f"{len(page_results)} results returned")
            results.extend(page_results)
            uri = json_data.get("next")

        return results

    def __get_cache_file(self, panelId: int) -> str:
        return os.path.join(self.cache_dir, f"panel_{panelId}.json")

    def __is_cached(self, cache_file: str):
        return os.path.exists(cache_file) and os.path.getsize(cache_file) > 0

    def __read_from_cache(self, cache_file: str) -> list[dict]:
        date_accessed = datetime.fromtimestamp(os.path.getmtime(cache_file))
        log.info(f"Reading from cache file: {cache_file} cached at {date_accessed}")
        with open(cache_file, "r") as f:
            return json.load(f)

    def __write_to_cache(self, cache_file: str, raw_results: list[dict]):
        log.debug(f"Writing to cache file: {cache_file}")
        with open(cache_file, "w") as f:
            json.dump(raw_results, f, indent=2)
