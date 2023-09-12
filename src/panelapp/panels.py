import re
import requests
from . config import Config


class PanelDto:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    @staticmethod
    def parse(json):
        id = json['id']
        name = json['name']
        return PanelDto(id, name)


class PanelFilter:

    def __init__(self, filters):
        self.filters = filters

    def filter(self, panels):
         return [
            item 
            for item in panels 
            if not any(
                re.search(filter, item.name, re.IGNORECASE) 
                for filter in self.filters
            )
        ]
    
class PanelApiClient:
    
    def fetch_panels(self):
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
    