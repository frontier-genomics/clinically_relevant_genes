import csv
from dataclasses import dataclass

from panelapp.config import Config
from panelapp.genes.GeneDto import GeneDto
from panelapp.panels.PanelDto import PanelDto

@dataclass
class ResultDto:
    hgnc_id: str
    gene_symbol: str
    hgnc_symbol: str
    ensembl_gene_id: str
    confidence_level: str
    panels:str
    
    @staticmethod
    def transform(panels: list[PanelDto], genes: list[GeneDto]) -> list["ResultDto"]:
        results: list[ResultDto] = []
        for gene in genes:
            print(f"🔵 Processing gene: {gene.gene_symbol} (HGNC ID: {gene.hgnc_id})")
            matched_panels = [panel for panel in panels if gene.panel_id == panel.id]
            result = ResultDto.create(gene, matched_panels)
            results.append(result)
        return results

    @staticmethod
    def read_from_csv(filename) -> list["ResultDto"]:
        rows = []
        with open(filename, 'r') as file:
            reader = csv.reader(file, delimiter='\t')
            next(reader)  # skip header
            for row in reader:
                rows.append(ResultDto(row[0], row[1], row[2], row[3], row[4], row[5]))
        return rows

    @staticmethod
    def write_to_csv(filename: str, results: list["ResultDto"]):
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file, delimiter='\t')
            writer.writerow(["hgnc_id", "gene_symbol", "hgnc_symbol", "ensembl_gene_id", "confidence_level", "panels"])
            for _ in results:
                writer.writerow([_.hgnc_id, _.gene_symbol, _.hgnc_symbol, _.ensembl_gene_id, _.confidence_level, _.panels])


    @staticmethod
    def create(gene: GeneDto, panels: list[PanelDto]) -> "ResultDto":
        return ResultDto(
            hgnc_id=gene.hgnc_id,
            gene_symbol=gene.gene_symbol,
            hgnc_symbol=gene.hgnc_symbol,
            ensembl_gene_id=gene.ensembl_gene_id,
            confidence_level=Config.CONFIDENCE_LEVEL,
            panels=",".join(str(panel.id) for panel in panels)
        )
    

