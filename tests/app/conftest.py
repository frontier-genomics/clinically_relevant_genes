# tests/conftest.py

import logging
import random
import string
from typing import Any

import pytest

from app.hgnc.HgncDto import HgncDto
from app.omim.OmimDto import OmimDto
from app.omim.OmimEntry import OmimEntry
from app.panelapp.GeneDto import GeneDto
from app.panelapp.GenePanelsDto import GenePanelsDto
from app.panelapp.PanelDto import PanelDto


def pytest_configure(config):
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def random_str(length: int = 8) -> str:
    return "".join(random.choices(string.ascii_letters + string.digits, k=length))


@pytest.fixture
def gene_builder():
    def _factory(**overrides: Any) -> GeneDto:
        defaults = dict(panel_id=1, hgnc_id=random_str(), gene_symbol=random_str(), hgnc_symbol=random_str(), ensembl_gene_id=random_str(), location=random_str(), mode=random_str())
        defaults.update(overrides)
        return GeneDto(**defaults)

    return _factory


@pytest.fixture
def panel_builder():
    def _factory(**overrides: Any) -> PanelDto:
        defaults = dict(id=1, name=random_str(), status=random_str(), version=random_str(), version_created=random_str(), disease_group=random_str(), disease_sub_group=random_str())
        defaults.update(overrides)
        return PanelDto(**defaults)

    return _factory


@pytest.fixture
def result_builder():
    def _factory(**overrides: Any) -> GenePanelsDto:
        defaults = dict(hgnc_id="HGNC:1234", gene_symbol="GENE1", hgnc_symbol="GENE1_B", ensembl_gene_id="ENSG00000123456", confidence_level=3, panels="1;2;3")
        defaults.update(overrides)
        return GenePanelsDto(**defaults)

    return _factory


@pytest.fixture
def hgnc_dto_builder():
    def _factory(**overrides: Any) -> HgncDto:
        defaults = dict(
            hgnc_id=random_str(),
            symbol=random_str(),
            name=random_str(),
            locus_group=random_str(),
            locus_type=random_str(),
            status=random_str(),
            location=random_str(),
            location_sortable=random_str(),
            alias_symbol=random_str(),
            alias_name=random_str(),
            prev_symbol=random_str(),
            prev_name=random_str(),
            gene_group=random_str(),
            gene_group_id=random_str(),
            date_approved_reserved=random_str(),
            date_symbol_changed=random_str(),
            date_name_changed=random_str(),
            date_modified=random_str(),
            entrez_id=random_str(),
            ensembl_gene_id=random_str(),
            vega_id=random_str(),
            ucsc_id=random_str(),
            ena=random_str(),
            refseq_accession=random_str(),
            ccds_id=random_str(),
            uniprot_ids=random_str(),
            pubmed_id=random_str(),
        )
        defaults.update(overrides)
        return HgncDto(**defaults)

    return _factory


@pytest.fixture
def omim_dto_builder():
    def _factory(**overrides: Any) -> OmimDto:
        defaults = dict(mim_number=random_str(), approved_gene_symbol=random_str(), entrez_gene_id=random_str(), ensembl_gene_id=random_str())
        defaults.update(overrides)
        return OmimDto(**defaults)

    return _factory


@pytest.fixture
def gene_panels_dto_builder():
    def _factory(**overrides: Any) -> GenePanelsDto:
        defaults = dict(hgnc_id=random_str(), gene_symbol=random_str(), hgnc_symbol=random_str(), ensembl_gene_id=random_str(), confidence_level=random_str(), panels=random_str())
        defaults.update(overrides)
        return GenePanelsDto(**defaults)

    return _factory


@pytest.fixture
def omim_entry_builder():
    def _factory(**overrides: Any) -> OmimEntry:
        defaults = dict(
            mim_number=random_str(),
            approved_gene_symbol=random_str(),
            entrez_gene_id=random_str(),
            ensembl_gene_id=random_str(),
            phenotypes="Some disease",
            chromosome="1",
            genomic_position_start="1000",
            genomic_position_end="2000",
            gene_name="Gene",
            gene_symbols="GENE",
            cyto_location="1p36",
            computed_cyto_location="1p36.3",
            comments="",
            mouse_gene_symbol_id="MGI:123456"
        )
        defaults.update(overrides)
        return OmimEntry(**defaults)

    return _factory
