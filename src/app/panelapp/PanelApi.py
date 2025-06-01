import logging
import os
import json
import requests
from abc import ABC, abstractmethod
from ..config import Config
from .PanelDto import PanelDto

log = logging.getLogger(__name__)

class IPanelApi(ABC):
    @abstractmethod
    def fetch_panels(self) -> list[PanelDto]:
        pass

class PanelApi(IPanelApi):
    def __init__(self):
        self.cache_file = ".cache/panels.json"
        os.makedirs(os.path.dirname(self.cache_file), exist_ok=True)

    def fetch_panels(self) -> list[PanelDto]:
        if not self.__is_cached():
            log.debug("🔵 Cache miss for panel api")
            data = self._fetch_raw_api_data()
            self.__write_to_cache(data)
        else:
            log.debug("🟡 Cache hit for panel api")
            
        records = self.__read_from_cache()   

        return [PanelDto.read_from_json(item) for item in records]

    def __read_from_cache(self):
        log.debug(f"Reading from cache file: {self.cache_file}")
        with open(self.cache_file, "r") as f:
            records = json.load(f)
        return records

    def __write_to_cache(self, raw_data):
        log.debug(f"Writing to cache file: {self.cache_file}")
        with open(self.cache_file, "w") as f:
            json.dump(raw_data, f, indent=2)

    def __is_cached(self):
        return os.path.exists(self.cache_file) and os.path.getsize(self.cache_file) > 0

    def _fetch_raw_api_data(self) -> list[dict]:
        uri = Config.BASE_URL + "/api/v1/panels/"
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
