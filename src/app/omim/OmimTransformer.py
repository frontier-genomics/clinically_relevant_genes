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
        log.info("\n\nFiltering on phenotypes")
        after = []
        i = 0
        distinct_inheritance = []
        for item in self.entries:
            i = i + 1
            log.debug("********************************************************")
            log.debug("Processing row %s with phenotypes '%s'", i, item.phenotypes)
            if not item.phenotypes or len(item.phenotypes.strip()) == 0:
                log.debug(f"❌ Removed due to missing phenotype.")
                continue

            log.debug(f"✅ The row has a phenotype present")

            phenotypes = [p.strip() for p in item.phenotypes.split(';')]
            # Check if any phenotype is allowed
            # - does not start with disallowed prefixes
            # - the third element in the phenotype description contains "(3)" indicating that the molecular basis of the disorder is known;

            any_allowed_phenotypes=False
            for phenotype in phenotypes:
                log.debug("👉 Checking phenotype '%s'", phenotype)

                disallowed=False
                for disallowed_prefix in disallowed_prefixes:
                    if phenotype.startswith(disallowed_prefix):
                        disallowed=True
                        break
                if disallowed:
                    log.debug(f"❌ Excluded because it starts with a disallowed_prefix")
                    continue

                log.debug(f"✅ The phenotype does not start with a disallowed prefix")

                required_mapping = ' (3)'
                if required_mapping not in phenotype:
                    log.debug(f"❌ Excluded because phenotype mapping is not {required_mapping} in phenotype")
                    continue

                log.debug(f"✅ The phenotype mapping contains the required mapping {required_mapping} in phenotype")

                any_allowed_phenotypes = True
                log.debug(f"✅ Allowing phenotype")

                # we can break because any allowed phenotype is sufficient
                break

            if any_allowed_phenotypes:
               after.append(item)

        self.entries = after
        log.info(f"Remaining entries: {len(self.entries)}")

    def get_unique_genes(self):
        log.info("Getting unique genes")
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
        log.info("Filtering with IDs")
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
