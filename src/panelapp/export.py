import csv

class GeneCsvWriter:
    
    def __init__(self, filename):
        self.filename = filename
        
    def write_genes(self, genes):
        with open(self.filename, 'w', newline='') as file:
            writer = csv.writer(file)

            writer.writerow(["id", "name", "location", "mode"])

            for gene in genes:
                writer.writerow([gene.id, gene.name, gene.location, gene.mode])