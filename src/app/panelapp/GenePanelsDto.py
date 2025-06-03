import csv
import logging
from collections import defaultdict
from dataclasses import dataclass

from app.common.config import Config
from .GeneDto import GeneDto
from .PanelDto import PanelDto

log = logging.getLogger(__name__)

@dataclass
class GenePanelsDto:
    hgnc_id: str
    gene_symbol: str
    hgnc_symbol: str
    ensembl_gene_id: str
    confidence_level: str
    panels:str
    
    @staticmethod
    def combine(panels: list[PanelDto], genes: list[GeneDto]) -> list["GenePanelsDto"]:
        if not panels or not genes:
            raise ValueError("Both panels and genes must be provided for transformation.")

        log.debug(f"🔍 Combining {len(panels)} panels and {len(genes)} genes into gene panels...")

        # Build a lookup for PanelDto by ID for quick access
        panel_lookup = {panel.id: panel for panel in panels}

        # Group genes by (hgnc_id, ensembl_gene_id, hgnc_symbol)
        grouped: dict[tuple[str, str, str], list[GeneDto]] = defaultdict(list)
        for gene in genes:
            key = (gene.hgnc_id, gene.ensembl_gene_id, gene.hgnc_symbol)
            grouped[key].append(gene)

        results: list[GenePanelsDto] = []
        for (hgnc_id, ensembl_id, hgnc_symbol), grouped_genes in grouped.items():
            # Sort to get first gene_symbol in ascending order
            grouped_genes.sort(key=lambda g: g.gene_symbol)
            representative = grouped_genes[0]

            # log a warning if the gene_symbol is not the same for all genes in the group
            if any(g.gene_symbol != representative.gene_symbol for g in grouped_genes):
                gene_symbol_list = ', '.join(g.gene_symbol for g in grouped_genes)
                log.warning(f"⚠️ Warning: Mismatched gene symbols for {hgnc_id} ({gene_symbol_list}). Using {representative.gene_symbol} as representative.")

            # Collect all matching panel IDs from the group
            panel_ids = set()
            for gene in grouped_genes:
                if gene.panel_id in panel_lookup:
                    panel_ids.add(panel_lookup[gene.panel_id].id)

            result = GenePanelsDto(
                hgnc_id=hgnc_id,
                gene_symbol=representative.gene_symbol,
                hgnc_symbol=hgnc_symbol,
                ensembl_gene_id=ensembl_id,
                confidence_level=Config.CONFIDENCE_LEVEL,
                panels=";".join(str(pid) for pid in sorted(panel_ids))
            )
            results.append(result)

        # Sort results
        results.sort(key=lambda r: (r.hgnc_id, r.ensembl_gene_id, r.hgnc_symbol))
        
        # Ensure no duplicates are present     
        duplicates = GenePanelsDto.get_duplicates(results)
        if(len(duplicates)==0):
            return results
        for duplicate in duplicates:
            log.error(f"⚠️ Duplicate found for hgnc_id: {duplicate}")
        raise ValueError(f"⚠️ Found {len(duplicates)} duplicate results")
        
    @staticmethod
    def get_duplicates(results: list["GenePanelsDto"]) -> list[str]:
        seen = set()
        duplicates = set()
        for result in results:
            if result.hgnc_id in seen:
                duplicates.add(result.hgnc_id)
            else:
                seen.add(result.hgnc_id)
        return list(duplicates)
    
    @staticmethod
    def read_from_csv(filename) -> list["GenePanelsDto"]:
        rows = []
        with open(filename, 'r', encoding='utf-8') as file:
            reader = csv.reader(file, delimiter='\t')
            next(reader)  # skip header
            for row in reader:
                rows.append(GenePanelsDto(row[0], row[1], row[2], row[3], row[4], row[5]))
        return rows

    @staticmethod
    def write_to_file(filename: str, results: list["GenePanelsDto"]):
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file, delimiter='\t')
            writer.writerow(["hgnc_id", "gene_symbol", "hgnc_symbol", "ensembl_gene_id", "confidence_level", "panels"])
            for _ in results:
                writer.writerow([_.hgnc_id, _.gene_symbol, _.hgnc_symbol, _.ensembl_gene_id, _.confidence_level, _.panels])


    @staticmethod
    def create(gene: GeneDto, panels: list[PanelDto]) -> "GenePanelsDto":
        return GenePanelsDto(
            hgnc_id=gene.hgnc_id,
            gene_symbol=gene.gene_symbol,
            hgnc_symbol=gene.hgnc_symbol,
            ensembl_gene_id=gene.ensembl_gene_id,
            confidence_level=Config.CONFIDENCE_LEVEL,
            panels=";".join(str(panel.id) for panel in panels)
        )
    

