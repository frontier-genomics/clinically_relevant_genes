import re
from panelapp.panels.PanelDto import PanelDto


class PanelFilter:

    def __init__(self, filters):
        self.filters = filters

    def filter(self, panels:list[PanelDto]) -> list[PanelDto]:
        return [
            item
            for item in panels
            if not any(
                re.search(filter, item.name, re.IGNORECASE)
                for filter in self.filters
            )
        ]
