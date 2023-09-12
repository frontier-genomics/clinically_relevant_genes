import re
import requests
from . config import Config

class GeneDto:
    def __init__(self, id, name, location, mode):
        self.id = id
        self.name = name
        self.location = location
        self.mode = mode

    @staticmethod
    def parse(json):
        gene_data = json.get('gene_data', {})
        grch_data = gene_data.get('ensembl_genes', {}).get('GRch38', {}).get('90', {})
        id = grch_data.get('ensembl_id')
        name = gene_data.get('hgnc_symbol')
        location = grch_data.get('location')
        mode = json.get('mode_of_inheritance')
        return GeneDto(id,name, location, mode)

class GeneFilter:

    def __init__(self, filters):
        self.filters = filters

    def filter(self, panels):
         return [
            item 
            for item in panels 
            if not any(
                re.search(filter, item.mode, re.IGNORECASE) 
                for filter in self.filters
            )
        ]

class GeneApiClient:

    def fetch_genes(self, panelId):
        genes=[]
        uri = Config.BASE_URL + f"/api/v1/panels/{panelId}/genes/?confidence_level=3"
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