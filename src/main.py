from panelapp.config import Config
from panelapp.panels import PanelApiClient, PanelFilter
from panelapp.genes import GeneApiClient, GeneFilter
from panelapp.export import GeneCsvWriter

panelApi = PanelApiClient()
geneApi = GeneApiClient()
panelFilter = PanelFilter(Config.EXCLUDE_PANELS)
geneFilter = GeneFilter(Config.EXCLUDE_PANELS)

panels = panelApi.fetch_panels()
print(f"Found {len(panels)} panels (before filtering)")
panels = panelFilter.filter(panels)
print(f"Found {len(panels)} panels (after filtering)")

genes = []

for panel in panels:
    results = geneApi.fetch_genes(panel.id)
    print(f"Found {len(results)} genes (before filtering)")
    results = geneFilter.filter(results)
    print(f"Found {len(results)} genes (after filtering)")
    genes.append(results)

writer = GeneCsvWriter(Config.FILE_NAME)
writer.write_genes(genes)