from dataclasses import dataclass


@dataclass
class OmimEntry:
    chromosome: str
    genomic_position_start: str
    genomic_position_end: str
    cyto_location: str
    computed_cyto_location: str
    mim_number: str
    gene_symbols: str
    gene_name: str
    approved_gene_symbol: str
    entrez_gene_id: str
    ensembl_gene_id: str
    comments: str
    phenotypes: str
    mouse_gene_symbol_id: str
