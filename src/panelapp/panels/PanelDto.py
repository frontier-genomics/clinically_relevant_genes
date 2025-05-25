import datetime
from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class PanelDto:
    id: int    
    name: str # Unique identifier for the panel. Example: 123
    status: str # public
    version: str # 4.4
    version_created: datetime # 2024-04-17T10:27:01.898431Z
    disease_group: Optional[str] = None # Skeletal disorders
    disease_sub_group: Optional[str] = None # Skeletal dysplasias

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
