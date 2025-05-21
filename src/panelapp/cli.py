import argparse

from .config import Config
from .genes.GeneApi import GeneApi
from .panels.PanelFilter import PanelFilter
from .panels.PanelApi import PanelApi
from .process import Process

def main():
    parser = argparse.ArgumentParser(description="Run the panel-gene processing pipeline.")
    parser.add_argument('--output', type=str, help='Optional output file to write results to as JSON')
    args = parser.parse_args()
    
    api = PanelApi()
    getGenes = GeneApi()
    filter = PanelFilter(Config.EXCLUDE_PANELS)
    
    process = Process(api.fetch_panels, filter.filter, getGenes, filter)
    results = process.execute()

    if args.output:
        import json
        with open(args.output, 'w') as f:
            json.dump([gene.__dict__ if hasattr(gene, '__dict__') else gene for gene in results], f, indent=2)
        print(f"Results written to {args.output}")
    else:
        print("Results:")
        for r in results:
            print(r)

if __name__ == "__main__":
    main()