import csv
from dataclasses import asdict, dataclass
from typing import List, Optional

@dataclass
class OmimDto:
   
    mim_number: Optional[str]               
    approved_gene_symbol: Optional[str]   
    entrez_gene_id: Optional[str]     
    ensembl_gene_id: Optional[str]      

    @staticmethod
    def read_from_file(file_path: str) -> List["OmimDto"]:
        items:list[OmimDto] = []
        with open(file_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f, delimiter='\t')
            for row in reader:
                data = {field: row.get(field)
                        for field in OmimDto.__annotations__}
                items.append(OmimDto(**data))
        return items

    @staticmethod
    def write_to_file(file_path: str, items: List["OmimDto"]):
        with open(file_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=list(
                OmimDto.__annotations__.keys()), delimiter='\t')
            writer.writeheader()
            for item in items:
                writer.writerow(asdict(item))
