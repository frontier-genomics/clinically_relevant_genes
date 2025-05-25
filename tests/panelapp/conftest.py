# tests/conftest.py

import pytest
import random
from datetime import datetime
from typing import Any, Optional

from panelapp.genes.GeneDto import GeneDto
from panelapp.panels.PanelDto import PanelDto

@pytest.fixture
def gene_dto_factory():
    def _factory(**overrides: Any) -> GeneDto:
        defaults = dict(
            panel_id=1,
            hgnc_id="HGNC:1234",
            gene_symbol="GENE1",
            hgnc_symbol="GENE1",
            ensembl_gene_id="ENSG00000123456",
            location="chr1:123456-123789",
            mode="monoallelic"
        )
        defaults.update(overrides)
        return GeneDto(**defaults)
    return _factory


@pytest.fixture
def panel_dto_factory():
    def _factory(**overrides: Any) -> PanelDto:
        defaults = dict(
            id=1,
            name="Test Panel",
            status="public",
            version="1.0",
            version_created=str(datetime.now()),
            disease_group="Skeletal disorders",
            disease_sub_group="Skeletal dysplasias"
        )
        defaults.update(overrides)
        return PanelDto(**defaults)
    return _factory
