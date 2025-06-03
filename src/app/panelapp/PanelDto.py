import csv
from dataclasses import dataclass
from typing import Optional, Dict, Any


@dataclass
class PanelDto:
    id: int
    name: str  # Unique identifier for the panel. Example: 123
    status: str  # public
    version: str  # 4.4
    version_created: str  # 2024-04-17T10:27:01.898431Z
    disease_group: Optional[str] = None  # Skeletal disorders
    disease_sub_group: Optional[str] = None  # Skeletal dysplasias

    @staticmethod
    def read_from_json(json: Dict[str, Any]) -> "PanelDto":
        return PanelDto(
            id=json["id"],
            name=json["name"],
            status=json["status"],
            version=json["version"],
            version_created=json["version_created"],
            disease_group=json.get("disease_group"),
            disease_sub_group=json.get("disease_sub_group"),
        )

    @staticmethod
    def read_tsv(filename: str) -> list["PanelDto"]:
        rows = []
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.reader(file, delimiter="\t")
            next(reader)  # skip header
            for row in reader:
                rows.append(PanelDto(int(row[0]), row[1], row[2], row[3], row[4], row[5], row[6]))
        return rows

    @staticmethod
    def write_tsv(filename: str, panels: list["PanelDto"]):
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file, delimiter="\t")
            writer.writerow(["id", "name", "status", "version", "version_created", "disease_group", "disease_sub_group"])
            for _ in panels:
                writer.writerow([_.id, _.name, _.status, _.version, _.version_created, _.disease_group, _.disease_sub_group])
