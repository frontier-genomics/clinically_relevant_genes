from panelapp.panels.PanelDto import PanelDto

def test_panel_can_be_parsed():
    result = {
            "id": 1141,
            "hash_id": None,
            "name": "Acute rhabdomyolysis",
            "disease_group": "Neurology and neurodevelopmental disorders",
            "disease_sub_group": "Neuromuscular disorders",
            "status": "public",
            "version": "1.15",
            "version_created": "2023-08-30T17:33:50.592227Z",
            "relevant_disorders": [
                "R419"
            ],
            "stats": {
                "number_of_genes": 66,
                "number_of_strs": 0,
                "number_of_regions": 0
            },
            "types": [
                {
                    "name": "GMS Rare Disease",
                    "slug": "gms-rare-disease",
                    "description": "This panel type is used for GMS panels that are not virtual (i.e. could be a wet lab test)"
                },
                {
                    "name": "GMS signed-off",
                    "slug": "gms-signed-off",
                    "description": "This panel has undergone review by a NHSE GMS disease specialist group and processes to be signed-off for use within the GMS."
                },
                {
                    "name": "GMS Rare Disease Virtual",
                    "slug": "gms-rare-disease-virtual",
                    "description": "This is a panel for the Genomic Medicine Service for an exome/genome/panel based test that requires a virtual gene panel for rare disease in the Test Directory."
                }
            ]
        }
    
    dto = PanelDto.read_from_json(result)

    assert dto.id == 1141
    assert dto.name == 'Acute rhabdomyolysis'