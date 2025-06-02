from typing import Callable, List
from app.combined.CombinedDto import CombinedDto
from app.hgnc.HgncDto import HgncDto
from app.omim.OmimDto import OmimDto
from app.panelapp.GenePanelsDto import GenePanelsDto

def test_in_omim_flag_on_entrez_id(
    hgnc_dto_builder: Callable[..., HgncDto],
    omim_dto_builder: Callable[..., OmimDto]
) -> None:
    # arrange
    hgnc: List[HgncDto] = [
        hgnc_dto_builder(entrez_id="101"),
        hgnc_dto_builder(entrez_id="102"),
        hgnc_dto_builder(entrez_id="103"),
    ]
    omim: List[OmimDto] = [
        omim_dto_builder(entrez_gene_id="101"),
        omim_dto_builder(entrez_gene_id="999"),
    ]
    genePanels: List[GenePanelsDto] = []
    
    # act
    combined: List[CombinedDto] = CombinedDto.combine(hgnc, omim, genePanels)
    
    # assert
    assert len(combined) == 1
    assert combined[0].in_omim is True  # 101 Found
    assert combined[0].in_hgnc is False # No GenePanels provided

def test_in_omim_flag_on_ensembl_gene_id(
    hgnc_dto_builder: Callable[..., HgncDto],
    omim_dto_builder: Callable[..., OmimDto]
) -> None:
    # arrange
    hgnc: List[HgncDto] = [
        hgnc_dto_builder(ensembl_gene_id="101"),
        hgnc_dto_builder(ensembl_gene_id="102"),
        hgnc_dto_builder(ensembl_gene_id="103"),
    ]
    omim: List[OmimDto] = [
        omim_dto_builder(ensembl_gene_id="101"),
        omim_dto_builder(ensembl_gene_id="999"),
    ]
    genePanels: List[GenePanelsDto] = []
    
    # act
    combined: List[CombinedDto] = CombinedDto.combine(hgnc, omim, genePanels)
    
    # assert
    assert len(combined) == 1
    assert combined[0].in_omim is True  # 101 Found
    assert combined[0].in_hgnc is False # No GenePanels provided


def test_in_panel_flag_on_hgnc_id(
    hgnc_dto_builder: Callable[..., HgncDto],
    gene_panels_dto_builder: Callable[..., GenePanelsDto]
) -> None:
    # arrange
    hgnc: List[HgncDto] = [
        hgnc_dto_builder(hgnc_id="101"),
        hgnc_dto_builder(hgnc_id="102"),
        hgnc_dto_builder(hgnc_id="103"),
    ]
    omim: List[OmimDto] = [
    ]
    genePanels: List[GenePanelsDto] = [
        gene_panels_dto_builder(hgnc_id="101"),
        gene_panels_dto_builder(hgnc_id="999"),
    ]

    # act
    combined: List[CombinedDto] = CombinedDto.combine(hgnc, omim, genePanels)
    
    # assert
    assert len(combined) == 1
    assert combined[0].in_hgnc is True  # 101 Found
    assert combined[0].in_omim is False # No Omim data provided

def test_in_panel_flag_on_ensembl_gene_id(
    hgnc_dto_builder: Callable[..., HgncDto],
    gene_panels_dto_builder: Callable[..., GenePanelsDto]
) -> None:
    # arrange
    hgnc: List[HgncDto] = [
        hgnc_dto_builder(ensembl_gene_id="101"),
        hgnc_dto_builder(ensembl_gene_id="102"),
        hgnc_dto_builder(ensembl_gene_id="103"),
    ]
    omim: List[OmimDto] = [
    ]
    genePanels: List[GenePanelsDto] = [
        gene_panels_dto_builder(ensembl_gene_id="101"),
        gene_panels_dto_builder(ensembl_gene_id="999"),
    ]

    # act
    combined: List[CombinedDto] = CombinedDto.combine(hgnc, omim, genePanels)
    
    # assert
    assert combined[0].in_hgnc is True  # 101 Found
    assert combined[0].in_omim is False

def test_combine_empty_lists() -> None:
    combined: List[CombinedDto] = CombinedDto.combine([], [], [])
    assert combined == []

def test_combine_no_matches() -> None:
    hgnc_records: List[HgncDto] = []
    combined: List[CombinedDto] = CombinedDto.combine(hgnc_records, [], [])
    for item in combined:
        assert item.in_omim is False
        assert item.in_hgnc is False