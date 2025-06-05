import csv
import logging
from dataclasses import asdict, dataclass, fields
from typing import Optional

from app.hgnc.HgncDto import HgncDto
from app.omim.OmimDto import OmimDto
from app.panelapp.GenePanelsDto import GenePanelsDto

log = logging.getLogger(__name__)


@dataclass
class CombinedDto(HgncDto):
    in_omim: Optional[bool] = False
    in_panelapp_uk: Optional[bool] = False

    @staticmethod
    def combine(hgnc_records: list[HgncDto], omim_records: list[OmimDto], gene_panels: list[GenePanelsDto]) -> list["CombinedDto"]:
        log.debug("Combining")
        omim_entrez_ids = {x.entrez_gene_id for x in omim_records if x.entrez_gene_id}
        omim_ensembl_gene_ids = {x.ensembl_gene_id for x in omim_records if x.ensembl_gene_id}
        hgnc_hgnc_ids = {x.hgnc_id for x in gene_panels if x.hgnc_id}
        hgnc_ensemble_gene_ids = {x.ensembl_gene_id for x in gene_panels if x.ensembl_gene_id}

        results: list[CombinedDto] = []
        for record in hgnc_records:
            in_omim: bool = False
            in_panelapp_uk: bool = False
            # Check if the record is in OMIM
            if record.entrez_id in omim_entrez_ids or record.ensembl_gene_id in omim_ensembl_gene_ids:
                in_omim = True
            # Check if the record is in PanelApp
            if record.hgnc_id in hgnc_hgnc_ids or record.ensembl_gene_id in hgnc_ensemble_gene_ids:
                in_panelapp_uk = True
            result = CombinedDto(**asdict(record), in_omim=in_omim, in_panelapp_uk=in_panelapp_uk)
            if in_panelapp_uk or in_omim:
                log.debug(f"Found in both OMIM and PanelApp: {result.hgnc_id} - {result.symbol}")
                results.append(result)
        return results

    @staticmethod
    def write_to_combined_file(file_path: str, items: list["CombinedDto"]) -> None:
        # Collect all field names from the dataclass, including inherited fields
        fieldnames = [f.name for f in fields(CombinedDto)]
        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t")
            writer.writeheader()
            for item in items:
                writer.writerow(asdict(item))
