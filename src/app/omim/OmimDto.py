from dataclasses import dataclass

@dataclass
class OmimDto:
    mim_number: str
    approved_gene_symbol: str
    entrez_gene_id: str
    ensembl_gene_id: str
