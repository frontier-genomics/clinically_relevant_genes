from panelapp.genes.GeneDto import GeneDto


class GeneExtractor:

    @staticmethod
    def get_distinct_names(genes: list[GeneDto]) -> list[str]:
        distinct_names = set(gene.gene_symbol for gene in genes)
        sorted_names = sorted(distinct_names)
        return sorted_names
