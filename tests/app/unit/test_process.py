import dataclasses
import json

from app.config import Config
from app.panelapp.GeneApi import GeneApi
from app.hgnc.HgncApi import HgncApi
from app.omim.OmimApi import OmimApi
from app.panelapp.PanelApi import PanelApi
from app.panelapp.PanelFilter import PanelFilter
from app.panelapp.GeneFilter import GeneFilter
from app.process import Process

def test_process_with_no_filters_passthrough():
    
    hgncApi = HgncApi()
    omimApi = OmimApi()
    panelApi = PanelApi()
    genesApi = GeneApi()
    panelFilter = PanelFilter([])
    geneFilter = GeneFilter([])

    process = Process(
        omimApi=omimApi,
        hgnc_api=hgncApi,
        panel_api=panelApi,
        filterPanels=panelFilter,
        genes_api=genesApi,
        filterGenes=geneFilter
    )
    process.execute()
