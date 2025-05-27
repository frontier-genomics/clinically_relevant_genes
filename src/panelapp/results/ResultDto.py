from collections import defaultdict
import csv
from dataclasses import dataclass
from datetime import datetime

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
        if not panels or not genes:
            raise ValueError("Both panels and genes must be provided for transformation.")

        print(f"🔍 Transforming {len(panels)} panels and {len(genes)} genes into results...")

        # Build a lookup for PanelDto by ID for quick access
        panel_lookup = {panel.id: panel for panel in panels}

        # Group genes by (hgnc_id, ensembl_gene_id, hgnc_symbol)
        grouped: dict[tuple[str, str, str], list[GeneDto]] = defaultdict(list)
        for gene in genes:
            key = (gene.hgnc_id, gene.ensembl_gene_id, gene.hgnc_symbol)
            grouped[key].append(gene)

        results: list[ResultDto] = []
        for (hgnc_id, ensembl_id, hgnc_symbol), grouped_genes in grouped.items():
            # Sort to get first gene_symbol in ascending order
            grouped_genes.sort(key=lambda g: g.gene_symbol)
            representative = grouped_genes[0]

            # log a warning if the gene_symbol is not the same for all genes in the group
            if any(g.gene_symbol != representative.gene_symbol for g in grouped_genes):
                gene_symbol_list = ', '.join(g.gene_symbol for g in grouped_genes)
                print(f"⚠️ Warning: Mismatched gene symbols for {hgnc_id} ({gene_symbol_list}). Using {representative.gene_symbol} as representative.")
            else:
                print(f"✅ All gene symbols match for {hgnc_id}. Using {representative.gene_symbol}.")

            # Collect all matching panel IDs from the group
            panel_ids = set()
            for gene in grouped_genes:
                if gene.panel_id in panel_lookup:
                    print(f"🔍 Found panel ID {gene.panel_id} for gene {gene.gene_symbol}")
                    panel_ids.add(panel_lookup[gene.panel_id].id)

            result = ResultDto(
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
        return results

    @staticmethod
    def handle_results(file:str, results: list["ResultDto"]):        
        duplicates = ResultDto.get_duplicates(results)
        if(len(duplicates)==0):
            print("✅ No duplicate results found")
            ResultDto.write_to_csv(file, results)
        else:
            print(f"⚠️ Found {len(duplicates)} duplicate results, writing to CSV")
            ResultDto.write_to_csv(file, duplicates)

    @staticmethod
    def write_report(file:str, results: list["ResultDto"]):

        duplicates = ResultDto.get_duplicates(results)
        with open(file, 'w') as f:
            f.write(f"Report generated at {datetime.now()}\n")
            f.write(f"Validating {len(results)} results...\n")
            f.write(f"Found {len(duplicates)} duplicate HGNC IDs:\n")
        
    @staticmethod
    def get_duplicates(results: list["ResultDto"]) -> list[str]:
        seen = set()
        duplicates = set()
        for result in results:
            if result.hgnc_id in seen:
                duplicates.add(result.hgnc_id)
            else:
                seen.add(result.hgnc_id)
        return list(duplicates)
    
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
            panels=";".join(str(panel.id) for panel in panels)
        )
    

