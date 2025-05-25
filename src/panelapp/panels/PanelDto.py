from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class PanelDto:
    id: int
    name: str
    disease_group: Optional[str] = None
    disease_sub_group: Optional[str] = None

    @staticmethod
    def parse(json: Dict[str, Any]) -> "PanelDto":
        return PanelDto(
            id=json['id'],
            name=json['name'],
            disease_group=json.get('disease_group'),
            disease_sub_group=json.get('disease_sub_group')
        )