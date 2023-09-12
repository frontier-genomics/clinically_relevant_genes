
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
        
        genes = []

        for panel in panels:
            results = self.getGenes(panel.id)
            print(f"Found {len(results)} genes (before filtering)")
            results = self.filterGenes(results)
            print(f"Found {len(results)} genes (after filtering)")
            genes.extend(results)

        return genes