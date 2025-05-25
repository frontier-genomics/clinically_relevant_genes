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
                rows.append(PanelDto(row[0], row[1],row[2], row[3], row[4],row[5], row[6]))
        return rows

    @staticmethod
    def read_genes(filename) -> list[GeneDto]:
        rows = []
        with open(filename, 'r') as file:
            reader = csv.reader(file, delimiter='\t')
            next(reader)  # skip header
            for row in reader:
                rows.append(GeneDto(row[0], row[1], row[2], row[3]))
        return rows

    @staticmethod
    def write_panels(filename:str, panels: list[PanelDto]):
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file, delimiter='\t')

            writer.writerow(["id", "name", "status", "version", "date", "disease_group", "disease_sub_group"])

            for panel in panels:
                writer.writerow([panel.id, panel.name, panel.status, panel.version, panel.version_created.isoformat(), panel.disease_group, panel.disease_sub_group])

    @staticmethod
    def write_genes(filename:str, genes: list[GeneDto]):
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file, delimiter='\t')

            writer.writerow(["id", "name", "location", "mode"])

            for gene in genes:
                writer.writerow([gene.id, gene.name, gene.location, gene.mode])
                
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