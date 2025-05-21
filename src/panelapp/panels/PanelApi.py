from abc import ABC, abstractmethod
from ..config import Config
from .PanelDto import PanelDto

import requests

class IPanelApi(ABC):
    @abstractmethod
    def fetch_panels(self) -> list[PanelDto]:
        pass
    
class PanelApi(IPanelApi):

    def fetch_panels(self) -> list[PanelDto]:
        panels=[]
        uri = Config.BASE_URL + "/api/v1/panels/"
        while True:
            # Call the panel app api
            print(f"Calling {uri}")
            response = requests.get(uri)
            json = response.json()
            results = json.get('results', [])
            print(f"{len(results)} results returned")

            # collect the results
            for result in results:
                panel = PanelDto.parse(result)
                panels.append(panel)

            # the next properly will be empty on the last page
            uri = json.get('next')
            if uri is None:
                break
        return panels