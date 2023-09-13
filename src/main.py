from panelapp.config import Config
from panelapp.panels import PanelApiClient, PanelFilter
from panelapp.genes import GeneApiClient, GeneFilter
from panelapp.export import CsvWriter
from panelapp.process import Process

panelApi = PanelApiClient()
panelFilter = PanelFilter(Config.EXCLUDE_PANELS)

geneApi = GeneApiClient()
geneFilter = GeneFilter(Config.EXCLUDE_GENES)

process = Process(panelApi.fetch_panels, panelFilter.filter, geneApi.fetch_genes, geneFilter.filter)
genes = process.execute()
writer = CsvWriter(Config.FILE_NAME)
writer.write_genes(genes)