import dataclasses
import json
from panelapp.panels.PanelApi import PanelApi

def test_fetch_panels_maps_json_to_dto():
   
    # arrange
    api = PanelApi()
    panels = api.fetch_panels()

    # debug
    for panel in panels:
        print(json.dumps(dataclasses.asdict(panel), indent=2, default=str))

    # assert
    panel = panels[0]
    assert panel.id == 1207
    assert panel.name == "Acute intermittent porphyria"
    assert panel.status == "public"
    assert panel.version == "1.3"
    assert panel.version_created == "2025-04-24T11:49:50.156610Z"
    assert panel.disease_group == ""
    assert panel.disease_sub_group == ""