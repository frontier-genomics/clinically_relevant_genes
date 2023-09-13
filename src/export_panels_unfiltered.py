from panelapp.panels import PanelApiClient
from panelapp.export import CsvWriter

panelApi = PanelApiClient()

panels = panelApi.fetch_panels()

writer = CsvWriter("exports/panelapp/unfiltered_panels.csv")
writer.write_panels(panels)