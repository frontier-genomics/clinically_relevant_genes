from panelapp.panels import PanelApiClient
from panelapp.genes import GeneApiClient
from panelapp.export import CsvWriter

genes = []

panelApi = PanelApiClient()
geneApi = GeneApiClient()

panels = panelApi.fetch_panels()
for panel in panels:
    results = geneApi.fetch_genes(panel.id)
    genes.extend(results)

writer = CsvWriter("exports/panelapp/unfiltered_genes.csv")
writer.write_genes(genes)