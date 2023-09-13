from panelapp.config import Config
from panelapp.files import Csv
from panelapp.panels import PanelFilter

filter = PanelFilter(Config.EXCLUDE_PANELS)
file_in = "files/panelapp/unfiltered_panels.csv"
file_out = "files/panelapp/filtered_panels.csv"

panels = Csv.read_panels(file_in)
print(f'Loaded {len(panels)} from {file_in}')

results = filter.filter(panels)
Csv.write_panels(file_out, results)
print(f'Filtered down to {len(results)} and written to {file_out}')

Csv.diff(file_in, file_out)
