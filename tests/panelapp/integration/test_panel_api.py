import json
from pathlib import Path
from unittest.mock import patch, Mock
from panelapp.panels.PanelApi import PanelApi
from panelapp.panels.PanelDto import PanelDto

def load_json(filename: str) -> dict:
    base_path = Path(__file__).parent  # directory where the test file lives
    file_path = base_path / filename
    with open(file_path, 'r') as f:
        return json.load(f)

@patch("panelapp.panels.PanelApi.requests.get")
def test_fetch_panels_maps_json_to_dto(mock_get):
    # Load test JSON from file
    fake_json = load_json("test_fetch_panels_maps_json_to_dto.json")

    # Setup the mock response
    mock_response = Mock()
    mock_response.json.return_value = fake_json
    mock_get.return_value = mock_response

    # Instantiate the API and fetch panels
    api = PanelApi()
    panels = api.fetch_panels()

    # Assertions
    assert len(panels) == len(fake_json["results"])
    for dto, json_panel in zip(panels, fake_json["results"]):
        assert dto.id == json_panel["id"]
        assert dto.name == json_panel["name"]
        assert dto.disease_group == json_panel.get("disease_group")
        assert dto.disease_sub_group == json_panel.get("disease_sub_group")