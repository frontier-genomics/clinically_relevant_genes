import csv
from dataclasses import asdict, dataclass
import os
from typing import List, Optional


@dataclass
class HgncDto:
    hgnc_id: Optional[str]
    symbol: Optional[str]
    name: Optional[str]
    locus_group: Optional[str]
    locus_type: Optional[str]
    status: Optional[str]
    location: Optional[str]
    location_sortable: Optional[str]
    alias_symbol: Optional[str]  # could be a list if needed
    alias_name: Optional[str]
    prev_symbol: Optional[str]
    prev_name: Optional[str]
    gene_group: Optional[str]
    gene_group_id: Optional[str]
    date_approved_reserved: Optional[str]
    date_symbol_changed: Optional[str]
    date_name_changed: Optional[str]
    date_modified: Optional[str]
    entrez_id: Optional[str]
    ensembl_gene_id: Optional[str]
    vega_id: Optional[str]
    ucsc_id: Optional[str]
    ena: Optional[str]
    refseq_accession: Optional[str]
    ccds_id: Optional[str]
    uniprot_ids: Optional[str]  # could be a list if needed
    pubmed_id: Optional[str]

    @staticmethod
    def read_from_file(file_path: str)->list["HgncDto"]:
        items = []
        with open(file_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f, delimiter='\t')
            for row in reader:
                gene_data = {field: row.get(field) for field in HgncDto.__annotations__}
                items.append(HgncDto(**gene_data))
        return items
    
    @staticmethod
    def write_to_file(file_path: str, items: List["HgncDto"]):
        with open(file_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=list(HgncDto.__annotations__.keys()), delimiter='\t')
            writer.writeheader()
            for item in items:
                writer.writerow(asdict(item))