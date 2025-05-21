class GeneDto:
    def __init__(self, id, name, location, mode):
        self.id = id
        self.name = name
        self.location = location
        self.mode = mode

    @staticmethod
    def parse(json):
        gene_data = json.get('gene_data', {})
        grch_data = gene_data.get('ensembl_genes', {}).get('GRch38', {}).get('90', {})
        id = grch_data.get('ensembl_id')
        name = gene_data.get('hgnc_symbol')
        location = grch_data.get('location')
        mode = json.get('mode_of_inheritance')
        return GeneDto(id,name, location, mode)