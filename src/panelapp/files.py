import csv

from .panels.PanelDto import PanelDto
from .genes.GeneDto import GeneDto


class Files:
    delimiter = '\t'

    @staticmethod
    def read_panels(filename)-> list[PanelDto]:
        rows = []
        with open(filename, 'r') as file:
            reader = csv.reader(file, delimiter='\t')
            next(reader)  # skip header
            for row in reader:
                rows.append(PanelDto(row[0], row[1],row[2], row[3], row[4], row[5], row[6]))
        return rows

    @staticmethod
    def read_genes(filename) -> list[GeneDto]:
        rows = []
        with open(filename, 'r') as file:
            reader = csv.reader(file, delimiter='\t')
            next(reader)  # skip header
            for row in reader:
                rows.append(GeneDto(row[0], row[1], row[2], row[3], row[4], row[5], row[6]))
        return rows

    @staticmethod
    def write_panels(filename:str, panels: list[PanelDto]):
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file, delimiter='\t')

            writer.writerow(["id", "name", "status", "version", "date", "disease_group", "disease_sub_group"])

            for p in panels:
                writer.writerow([p.id, p.name, p.status, p.version, p.version_created.isoformat(), p.disease_group, p.disease_sub_group])

    @staticmethod
    def write_genes(filename:str, genes: list[GeneDto]):
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file, delimiter='\t')

            writer.writerow(["panel_id","hgnc_id", "gene_symbol", "hgnc_symbol","ensembl_gene_id","location", "mode"])

            for g in genes:
                writer.writerow([g.panel_id,g.hgnc_id, g.gene_symbol,g.hgnc_symbol,g.ensembl_gene_id, g.location, g.mode])
                
    @staticmethod
    def write_distinct_genes(filename:str, genes: list[str]):
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file, delimiter='\t')

            writer.writerow(["name"])

            for gene in genes:
                writer.writerow([gene])

    @staticmethod
    def diff(inputFile1:str, inputFile2:str, outputFile:str):
        with open(inputFile1) as file_1, open(inputFile2) as file_2:
            contents_1 = file_1.readlines()
            contents_2 = file_2.readlines()            
                    
        with open(outputFile, 'w', newline='') as out:
            for l in contents_1:
                if l not in contents_2:
                    out.write(l)