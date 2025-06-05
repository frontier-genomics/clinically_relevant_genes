import csv
from dataclasses import asdict, dataclass
from typing import List


@dataclass
class OmimDto:
    mim_number: str
    approved_gene_symbol: str
    entrez_gene_id: str
    ensembl_gene_id: str

    @staticmethod
    def read_tsv(file_path: str) -> List["OmimDto"]:
        required_fields = list(OmimDto.__annotations__.keys())
        with open(file_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter="\t")
            if reader.fieldnames != required_fields:
                raise ValueError(f"Incorrect fields. {reader.fieldnames} do not match fields {required_fields}")
            instances: list[OmimDto] = []
            for row in reader:
                for field in required_fields:
                    if row[field].strip() == "":
                        raise ValueError(f"Missing value for field '{field}' in row: {row}")
                instances.append(OmimDto(**{field: row[field] for field in required_fields}))

            if not instances:
                raise ValueError(f"No rows found in file {file_path}")

            return instances

    @staticmethod
    def write_tsv(file_path: str, items: List["OmimDto"]):
        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(OmimDto.__annotations__.keys()), delimiter="\t")
            writer.writeheader()
            for item in items:
                writer.writerow(asdict(item))
