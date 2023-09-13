from panelapp.config import Config
from panelapp.files import Csv
from panelapp.genes import GeneFilter

filter = GeneFilter(Config.EXCLUDE_GENES)
file_in = "files/panelapp/unfiltered_genes.csv"
file_out = "files/panelapp/filtered_genes.csv"

genes = Csv.read_genes(file_in)
print(f'Loaded {len(genes)} genes from {file_in}')

results = filter.filter(genes)

Csv.write_genes(file_out, results)
print(f'Filtered down to {len(results)} and written to {file_out}')

Csv.diff(file_in, file_out)
