from typing import List
from .OmimDto import OmimDto
from .OmimEntry import OmimEntry

class OmimTransformer:
    def __init__(self, entries: List[OmimEntry]):
        self.entries:list[OmimEntry] = entries

    def filter_on_phenotype(self):
        filtered :list[OmimEntry]= []
        for item in self.entries:
            remove_item = False
            for phenotype in item.phenotypes.split(';'):
                if item.phenotypes.strip() == '' or '?' in phenotype or '[' in phenotype or ']' in phenotype or '{' in phenotype or '}' in phenotype:
                    remove_item = True
                    break
            if not remove_item:
                filtered.append(item)
        self.entries = filtered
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
            if item.entrez_gene_id and item.entrez_gene_id.lower() != 'null' or item.ensembl_gene_id != ''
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
