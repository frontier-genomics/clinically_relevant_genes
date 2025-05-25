import datetime
from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class PanelDto:
    id: int
    name: str
    status: str
    version: str
    version_created: datetime
    disease_group: Optional[str] = None
    disease_sub_group: Optional[str] = None

    @staticmethod
    def parse(json: Dict[str, Any]) -> "PanelDto":
        return PanelDto(
            id=json['id'],
            name=json['name'],
            status=json['status'],
            version=json['version'],
            version_created=datetime.datetime.fromisoformat(json['version_created'].replace('Z', '+00:00')),
            disease_group=json.get('disease_group'),
            disease_sub_group=json.get('disease_sub_group'),
        )
