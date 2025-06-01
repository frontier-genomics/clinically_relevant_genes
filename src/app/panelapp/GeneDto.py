import csv
from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class GeneDto:
    panel_id: int
    hgnc_id: str
    gene_symbol: str
    hgnc_symbol: str
    ensembl_gene_id: str
    location: str
    mode: str

    @staticmethod
    def read_from_json(json: Dict[str, Any]) -> "GeneDto":
        gene_data = json.get('gene_data', {})
        grch_data = gene_data.get('ensembl_genes', {}).get('GRch38', {}).get('90', {})

        return GeneDto(
            panel_id=json.get('panel').get('id'),
            hgnc_id=gene_data.get('hgnc_id'),
            gene_symbol=gene_data.get('gene_symbol'),
            hgnc_symbol=gene_data.get('hgnc_symbol'),            
            ensembl_gene_id=grch_data.get('ensembl_id'),
            location=grch_data.get('location'),
            mode=json.get('mode_of_inheritance')
        )

    @staticmethod
    def read_from_csv(filename :str) -> list["GeneDto"]:
        rows = []
        with open(filename, 'r') as file:
            reader = csv.reader(file, delimiter='\t')
            next(reader)  # skip header
            for row in reader:
                rows.append(GeneDto(row[0], row[1], row[2], row[3], row[4], row[5], row[6]))
        return rows

    @staticmethod
    def write_to_csv(filename: str, genes: list["GeneDto"]):
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file, delimiter='\t')
            writer.writerow(["panel_id", "hgnc_id", "gene_symbol", "hgnc_symbol", "ensembl_gene_id", "location", "mode"])
            for _ in genes:
                writer.writerow([_.panel_id, _.hgnc_id, _.gene_symbol, _.hgnc_symbol, _.ensembl_gene_id, _.location, _.mode])
