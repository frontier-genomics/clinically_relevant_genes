import os
import json
import requests
from abc import ABC, abstractmethod
from ..config import Config
from .PanelDto import PanelDto

class IPanelApi(ABC):
    @abstractmethod
    def fetch_panels(self) -> list[PanelDto]:
        pass

class PanelApi(IPanelApi):
    def __init__(self, cache_file=".cache/panels.json"):
        self.cache_file = cache_file
        os.makedirs(os.path.dirname(self.cache_file), exist_ok=True)

    def fetch_panels(self) -> list[PanelDto]:
        if os.path.exists(self.cache_file) and os.path.getsize(self.cache_file) > 0:
            print("🟡 Cache hit for panels (JSON)")
            with open(self.cache_file, "r") as f:
                raw_data = json.load(f)
        else:
            print("🔵 Cache miss for panels")
            raw_data = self._fetch_raw_api_data()
            with open(self.cache_file, "w") as f:
                json.dump(raw_data, f, indent=2)

        return [PanelDto.read_from_json(item) for item in raw_data]

    def _fetch_raw_api_data(self) -> list[dict]:
        uri = Config.BASE_URL + "/api/v1/panels/"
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
