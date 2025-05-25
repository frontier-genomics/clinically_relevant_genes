import dataclasses
import json

from panelapp.genes.GeneApi import GeneApi


def test_api_return_result():
    # arrange
    api = GeneApi()

    # act
    genes = api.fetch_genes(1207)

    # debug
    for gene in genes:
        print(json.dumps(dataclasses.asdict(gene), indent=2, default=str))

    # assert
    assert len(genes) == 1
    gene = genes[0]
    assert gene.panel_id == 1207
    assert gene.hgnc_id == "HGNC:4982"
    assert gene.gene_symbol == "HMBS"
    assert gene.hgnc_symbol == "HMBS"
    assert gene.ensembl_gene_id =="ENSG00000256269"
    assert gene.location == "11:119084866-119093549"
    assert gene.mode == "MONOALLELIC, autosomal or pseudoautosomal, imprinted status unknown"
