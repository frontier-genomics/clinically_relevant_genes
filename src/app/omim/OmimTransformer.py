import logging
from typing import List

from .OmimDto import OmimDto
from .OmimEntry import OmimEntry

log = logging.getLogger(__name__)


class OmimTransformer:
    def __init__(self, entries: List[OmimEntry]):
        self.entries: list[OmimEntry] = entries

    # see
    # https://www.omim.org/help/faq
    def filter_on_all(self):
        (self.filter_on_phenotype(['?', '[', '{']))
        return self

    def filter_on_phenotype(self, disallowed_prefixes: list[str]) -> None:
        logging.info("Filtering on phenotypes")
        after = []
        i = 0
        distinct_inheritance = []
        for item in self.entries:
            i = i + 1
            logging.debug("Processing row %s with phenotypes '%s'", i, item.phenotypes)
            if not item.phenotypes or len(item.phenotypes.strip()) == 0:
                logging.debug(f"❌ Removed due to missing phenotype: {item}")
                continue

            log.debug(f"Examining phenotypes: {item.phenotypes}")

            phenotypes = item.phenotypes.split(';')
            # Check if any phenotype is allowed (does not start with disallowed prefixes)
            any_allowed_phenotypes = any(
                not any(phenotype.strip().startswith(disallowed_prefix) for disallowed_prefix in disallowed_prefixes)
                for phenotype in phenotypes
            )

            if not any_allowed_phenotypes:
                logging.debug(f"❌ Removed due to all phenotypes disallowed: {item.phenotypes}")
                continue

            logging.debug(f"✅ Keeping phenotype: {item.phenotypes}")
            after.append(item)

        self.entries = after
        log.info(f"Remaining entries: {len(self.entries)}")

    def get_unique_genes(self):
        logging.info("Getting unique genes")
        seen = set()
        unique = []
        for item in self.entries:
            key = (
                item.chromosome,
                item.genomic_position_start,
                item.genomic_position_end,
                item.mim_number,
                item.approved_gene_symbol,
                item.entrez_gene_id,
                item.ensembl_gene_id
            )
            if key not in seen:
                seen.add(key)
                unique.append(item)
        self.entries = unique
        log.info(f"Remaining entries: {len(self.entries)}")
        return self

    def filter_with_ids(self):
        logging.info("Filtering with IDs")
        self.entries = [
            item for item in self.entries
            if len(item.entrez_gene_id) > 0 or len(item.ensembl_gene_id) > 0
        ]
        log.info(f"Remaining entries: {len(self.entries)}")
        return self

    def to_dtos(self) -> List[OmimDto]:
        return [
            OmimDto(
                mim_number=item.mim_number,
                approved_gene_symbol=item.approved_gene_symbol,
                entrez_gene_id=item.entrez_gene_id,
                ensembl_gene_id=item.ensembl_gene_id
            )
            for item in self.entries
        ]
