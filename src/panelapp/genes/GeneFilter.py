import re
from panelapp.genes.GeneDto import GeneDto


class GeneFilter:

    def __init__(self, filters):
        self.filters = filters

    def filter(self, genes: list[GeneDto]) -> list[GeneDto]:
        return [
            item
            for item in genes
            if not any(
                re.search(filter, item.mode, re.IGNORECASE)
                for filter in self.filters
            )
        ]
