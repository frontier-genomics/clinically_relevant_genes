from panelapp.panels import PanelApiClient
from panelapp.genes import GeneApiClient

panelApi = PanelApiClient()
geneApi = GeneApiClient()

panels = panelApi.fetch_panels()
print(f"Found {len(panels)} panels")
for panel in panels:
    genes = geneApi.fetch_genes(panel.id)
    print(f"Found {len(genes)} genes")

