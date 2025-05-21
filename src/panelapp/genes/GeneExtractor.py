class GeneExtractor:

    @staticmethod
    def get_distinct_names(genes):
        distinct_names = set(gene.name for gene in genes)
        sorted_names = sorted(distinct_names)
        return sorted_names