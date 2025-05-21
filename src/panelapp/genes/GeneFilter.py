import re


class GeneFilter:

    def __init__(self, filters):
        self.filters = filters

    def filter(self, genes):
         return [
            item
            for item in genes
            if not any(
                re.search(filter, item.mode, re.IGNORECASE)
                for filter in self.filters
            )
        ]