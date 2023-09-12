
class Process:
    # pass in functions to retreive and filter panels and genes
    def __init__(self, getPanels, filterPanels, getGenes, filterGenes):
        self.getPanels = getPanels
        self.filterPanels = filterPanels
        self.getGenes = getGenes
        self.filterGenes = filterGenes

    # Orchestrates the process without referencing the concrete types
    # performing the work to improve testability
    def execute(self):
                
        panels = self.getPanels()
        
        print(f"Found {len(panels)} panels (before filtering)")
        panels = self.filterPanels(panels)
        print(f"Found {len(panels)} panels (after filtering)")
        
        results = []

        for panel in panels:
            genes = self.getGenes(panel.id)

            print(f"Found {len(genes)} genes (before filtering)")
            genes = self.filterGenes(genes)
            print(f"Found {len(genes)} genes (after filtering)")

            results.extend(genes)

        return results