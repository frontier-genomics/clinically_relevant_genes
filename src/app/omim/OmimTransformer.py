from typing import List
from .OmimDto import OmimDto
from .OmimEntry import OmimEntry

class OmimTransformer:
    def __init__(self, entries: List[OmimEntry]):
        self.entries:list[OmimEntry] = entries
    
    # https://www.omim.org/help/faq
    # Brackets, "[ ]", indicate "nondiseases," mainly genetic variations that lead to apparently abnormal laboratory test values (e.g., dysalbuminemic euthyroidal hyperthyroxinemia).
    # Braces, "{ }", indicate mutations that contribute to susceptibility to multifactorial disorders (e.g., diabetes, asthma) or to susceptibility to infection (e.g., malaria).
    # A question mark, "?", before the phenotype name indicates that the relationship between the phenotype and gene is provisional. More details about this relationship are provided in the comment field of the map and in the gene and phenotype OMIM entries.
    def filter_on_phenotype(self):
        self.entries = [
            item for item in self.entries
            if item.phenotypes.strip() != '' and not any(
                char in phenotype for phenotype in item.phenotypes.split(';')
                for char in ['?', '[', ']', '{', '}']
            )
        ]
        return self
    
    def get_unique_genes(self):
        seen = set()
        unique = []
        for item in self.entries:
            key = (
                item.chromosome, item.genomic_position_start,
                item.genomic_position_end, item.mim_number,
                item.approved_gene_symbol, item.entrez_gene_id, item.ensembl_gene_id
            )
            if key not in seen:
                seen.add(key)
                unique.append(item)
        self.entries = unique
        return self

    def filter_with_ids(self):
        self.entries = [
            item for item in self.entries
            if len(item.entrez_gene_id) > 0 or len(item.ensembl_gene_id)>0
        ]
        return self

    def to_dtos(self) -> List[OmimDto]:
        return [
            OmimDto(
                mim_number=item.mim_number,
                approved_gene_symbol=item.approved_gene_symbol,
                entrez_gene_id=item.entrez_gene_id,
                ensembl_gene_id=item.ensembl_gene_id
            )
            for item in self.entries
        ]
