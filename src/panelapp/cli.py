import argparse
import json

from .config import Config
from .genes.GeneApi import GeneApi
from .genes.GeneFilter import GeneFilter
from .panels.PanelApi import PanelApi
from .panels.PanelFilter import PanelFilter
from .process import Process


def main():
    parser = argparse.ArgumentParser(description="Run the panel-gene processing pipeline.")
    parser.add_argument('--output', type=str, help='Optional output file to write results to as JSON')
    args = parser.parse_args()
    
    print("Initializing APIs and filters...")
    panelApi = PanelApi()
    genesApi = GeneApi()
    panelFilter = PanelFilter(Config.EXCLUDE_PANELS)
    geneFilter = GeneFilter(Config.EXCLUDE_GENES)
    
    print("Starting processing...")
    process = Process(panelApi, panelFilter, genesApi, geneFilter)
    results = process.execute()
    print(f"Processing complete. Number of results: {len(results)}")

    if args.output:
        try:
            with open(args.output, 'w') as f:
                json.dump(
                    [gene.__dict__ if hasattr(gene, '__dict__') else gene for gene in results],
                    f,
                    indent=2
                )
            print(f"Results written to {args.output}")
        except Exception as e:
            logger.error(f"Failed to write output file: {e}")
    else:
        print("Printing results to stdout")
        for r in results:
            print(r)

if __name__ == "__main__":
    main()