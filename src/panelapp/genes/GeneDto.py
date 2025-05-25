from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class GeneDto:
    id: Optional[str]
    name: Optional[str]
    location: Optional[str]
    mode: Optional[str]

    @staticmethod
    def parse(json: Dict[str, Any]) -> "GeneDto":
        gene_data = json.get('gene_data', {})
        grch_data = gene_data.get('ensembl_genes', {}).get('GRch38', {}).get('90', {})

        return GeneDto(
            id=grch_data.get('ensembl_id'),
            name=gene_data.get('hgnc_symbol'),
            location=grch_data.get('location'),
            mode=json.get('mode_of_inheritance')
        )
