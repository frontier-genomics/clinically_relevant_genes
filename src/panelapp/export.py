import csv

class CsvWriter:
    
    def __init__(self, filename):
        self.filename = filename
        
    def write_panels(self, panels):
        with open(self.filename, 'w', newline='') as file:
            writer = csv.writer(file)

            writer.writerow(["id", "name"])

            for panel in panels:
                writer.writerow([panel.id, panel.name])

    def write_genes(self, genes):
        with open(self.filename, 'w', newline='') as file:
            writer = csv.writer(file)

            writer.writerow(["id", "name", "location", "mode"])

            for gene in genes:
                writer.writerow([gene.id, gene.name, gene.location, gene.mode])