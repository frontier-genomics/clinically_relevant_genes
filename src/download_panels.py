from panelapp.panels import PanelApiClient
from panelapp.files import Csv

file = "files/panelapp/unfiltered_panels.csv"
api = PanelApiClient()
panels = api.fetch_panels()
Csv.write_panels(file, panels)
print(f"Downloaded {len(panels)} panels and written them to {file}")
