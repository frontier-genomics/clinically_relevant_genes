from panelapp.genes import GeneApiClient
from panelapp.files import Csv


file_in = "files/panelapp/filtered_panels.csv"
file_out = "files/panelapp/unfiltered_genes.csv"

panels = Csv.read_panels(file_in)
print(f'Loaded {len(panels)} from {file_in}')

api = GeneApiClient()
genes = []
for panel in panels:
    results = api.fetch_genes(panel.id)
    genes.extend(results)

Csv.write_genes(file_out, genes)
print(f'Downloaded {len(genes)} to {file_out}')
