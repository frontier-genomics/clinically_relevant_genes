import csv
from dataclasses import dataclass
import os
from typing import Optional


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
    def read_gene_tsv(file_path: str)->list["HgncDto"]:
        items = []
        with open(file_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f, delimiter='\t')
            for row in reader:
                gene_data = {field: row.get(field) for field in HgncDto.__annotations__}
                items.append(HgncDto(**gene_data))
        return items