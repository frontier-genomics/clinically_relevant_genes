from abc import ABC, abstractmethod
from ..config import Config
from .GeneDto import GeneDto


import requests

class IGeneApi(ABC):
    @abstractmethod
    def fetch_genes(self, panelId:int) -> list[GeneDto]:
        pass

class GeneApi:

    def fetch_genes(self, panelId:int) -> list[GeneDto]:
        genes=[]
        uri = Config.BASE_URL + f"/api/v1/panels/{panelId}/genes/?confidence_level=" + str(Config.CONFIDENCE_LEVEL)
        while True:
            # Call the panel app api
            print(f"Calling {uri}")
            response = requests.get(uri)
            json = response.json()
            results = json.get('results', [])
            print(f"{len(results)} results returned")

            # collect the results
            for result in results:
                gene = GeneDto.parse(result)
                genes.append(gene)

            # the next properly will be empty on the last page
            uri = json.get('next')
            if uri is None:
                break

        return genes