import csv
import difflib

from . panels import PanelDto
from . genes import GeneDto


class Csv:

    @staticmethod
    def read_panels(filename):
        rows = []
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # skip header
            for row in reader:
                rows.append(PanelDto(row[0], row[1]))
        return rows

    @staticmethod
    def read_genes(filename):
        rows = []
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # skip header
            for row in reader:
                rows.append(GeneDto(row[0], row[1], row[2], row[3]))
        return rows

    @staticmethod
    def write_panels(filename, panels):
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)

            writer.writerow(["id", "name"])

            for panel in panels:
                writer.writerow([panel.id, panel.name])

    @staticmethod
    def write_genes(filename, genes):
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)

            writer.writerow(["id", "name", "location", "mode"])

            for gene in genes:
                writer.writerow([gene.id, gene.name, gene.location, gene.mode])

    @staticmethod
    def diff(filename1, filename2):
        deleted = []
        added = []
        with open(filename1) as file_1, open(filename2) as file_2:
            contents_1 = file_1.readlines()
            contents_2 = file_2.readlines()            
            for l in contents_1:
                if l not in contents_2:
                    deleted.append(l)
            for l in contents_2:
                if l not in contents_1:
                    added.append(l)
            print('Deleted lines:')
            print(''.join(deleted))
            print('Added lines:')
            print(''.join(added))
            