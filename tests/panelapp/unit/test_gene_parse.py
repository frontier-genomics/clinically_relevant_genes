from panelapp.genes.GeneDto import GeneDto

def test_gene_can_be_parsed():
    result = {
            "gene_data": {
                "alias": [
                    "NPD002",
                    "MGC14452"
                ],
                "biotype": "protein_coding",
                "hgnc_id": "HGNC:21497",
                "gene_name": "acyl-CoA dehydrogenase family member 9",
                "omim_gene": [
                    "611103"
                ],
                "alias_name": None,
                "gene_symbol": "ACAD9",
                "hgnc_symbol": "ACAD9",
                "hgnc_release": "2017-11-03",
                "ensembl_genes": {
                    "GRch37": {
                        "82": {
                            "location": "3:128598439-128634910",
                            "ensembl_id": "ENSG00000177646"
                        }
                    },
                    "GRch38": {
                        "90": {
                            "location": "3:128879596-128916067",
                            "ensembl_id": "ENSG00000177646"
                        }
                    }
                },
                "hgnc_date_symbol_changed": "2003-06-18"
            },
            "entity_type": "gene",
            "entity_name": "ACAD9",
            "confidence_level": "3",
            "penetrance": None,
            "mode_of_pathogenicity": "",
            "publications": [
                "17564966",
                "23836383"
            ],
            "evidence": [
                "NHS GMS",
                "Expert Review Green"
            ],
            "phenotypes": [
                "Mitochondrial complex I deficiency, nuclear type 20, OMIM:611126"
            ],
            "mode_of_inheritance": "BIALLELIC, autosomal or pseudoautosomal",
            "tags": [],
            "panel": {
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
                        "name": "GMS Rare Disease Virtual",
                        "slug": "gms-rare-disease-virtual",
                        "description": "This is a panel for the Genomic Medicine Service for an exome/genome/panel based test that requires a virtual gene panel for rare disease in the Test Directory."
                    },
                    {
                        "name": "GMS Rare Disease",
                        "slug": "gms-rare-disease",
                        "description": "This panel type is used for GMS panels that are not virtual (i.e. could be a wet lab test)"
                    },
                    {
                        "name": "GMS signed-off",
                        "slug": "gms-signed-off",
                        "description": "This panel has undergone review by a NHSE GMS disease specialist group and processes to be signed-off for use within the GMS."
                    }
                ]
            },
            "transcript": None
        }
    
    dto = GeneDto.read_from_json(result)

    assert dto.hgnc_id == 'HGNC:21497'
    assert dto.gene_symbol == 'ACAD9'
    assert dto.location == '3:128879596-128916067'
    assert dto.mode == 'BIALLELIC, autosomal or pseudoautosomal'