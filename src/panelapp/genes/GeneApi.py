import os
import json
import requests
from abc import ABC, abstractmethod
from ..config import Config
from .GeneDto import GeneDto

class IGeneApi(ABC):
    @abstractmethod
    def fetch_genes(self, panelId: int) -> list[GeneDto]:
        pass

class GeneApi(IGeneApi):
    def __init__(self, cache_dir=".cache/genes"):
        self.cache_dir = cache_dir
        os.makedirs(self.cache_dir, exist_ok=True)

    def _get_cache_file(self, panelId: int) -> str:
        return os.path.join(self.cache_dir, f"panel_{panelId}.json")

    def fetch_genes(self, panelId: int) -> list[GeneDto]:
        cache_file = self._get_cache_file(panelId)

        if os.path.exists(cache_file) and os.path.getsize(cache_file) > 0:
            print(f"🟡 Cache hit for genes (panel {panelId})")
            with open(cache_file, "r") as f:
                raw_results = json.load(f)
        else:
            print(f"🔵 Cache miss for genes (panel {panelId})")
            raw_results = self._fetch_raw_api_data(panelId)
            with open(cache_file, "w") as f:
                json.dump(raw_results, f, indent=2)

        # Convert raw API results to GeneDto objects
        return [GeneDto.read_from_json(item) for item in raw_results]

    def _fetch_raw_api_data(self, panelId: int) -> list[dict]:
        uri = f"{Config.BASE_URL}/api/v1/panels/{panelId}/genes/?confidence_level={Config.CONFIDENCE_LEVEL}"
        results = []

        while uri:
            print(f"Calling {uri}")
            response = requests.get(uri)
            response.raise_for_status()
            json_data = response.json()
            page_results = json_data.get("results", [])
            print(f"{len(page_results)} results returned")
            results.extend(page_results)
            uri = json_data.get("next")

        return results
