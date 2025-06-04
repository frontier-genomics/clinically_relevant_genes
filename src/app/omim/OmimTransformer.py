import inspect
import logging
from typing import List
from .OmimDto import OmimDto
from .OmimEntry import OmimEntry
log = logging.getLogger(__name__)

class OmimTransformer:
    def __init__(self, entries: List[OmimEntry]):
        self.entries:list[OmimEntry] = entries

    # see
    # https://www.omim.org/help/faq
    def filter_on_all(self):
        logging.debug("Filtering on all entries")
        (self.filter_on_having_phenotype()
            .filter_on_phenotype(['?','[','{']))
        return self

    def filter_on_having_phenotype(self):
        self.log_before()
        after = []
        for item in self.entries:
            if item.phenotypes and len(item.phenotypes.strip()) > 0:
                after.append(item)
            else:
                logging.debug(f"❌ Removed due to missing phenotype: {item}")
        self.entries = after
        self.log_after()
        return self

    def filter_on_phenotype(self, disallowed_prefixes: list[str]) -> None:
        self.log_before()
        before = self.entries
        after = []

        for item in self.entries:
            if not item.phenotypes or len(item.phenotypes.strip()) == 0:
                logging.debug(f"Removed due to missing phenotype: {item}")
                continue

            log.debug(f"Examining phenotypes: {item.phenotypes}")

            phenotypes = item.phenotypes.split(';')
            # Check if any phenotype is allowed (does not start with disallowed prefixes)
            allowed = any(
                not any(phenotype.strip().startswith(disallowed_prefix) for disallowed_prefix in disallowed_prefixes)
                for phenotype in phenotypes
            )

            if allowed:
                logging.debug(f"Keeping phenotype: {item.phenotypes}")
                after.append(item)
            else:
                logging.debug(f"Removed due to all phenotypes disallowed: {item.phenotypes}")

        self.entries = after
        self.log_removed_phenotypes(before, disallowed_prefixes, after)
        self.log_after()

    @staticmethod
    def log_removed_phenotypes(before_entries: list, disallowed_prefixes:list, after_entries: list) -> None:
        before_set = {item.phenotypes for item in before_entries}
        after_set = {item.phenotypes for item in after_entries}
        removed = before_set - after_set

        prefixes = str.join(" ", disallowed_prefixes)
        log.info(f"➡️Removing {len(removed)} phenotypes with prefixes: {prefixes} ")
        for phenotype in removed:
            logging.debug(f"❌ Removed phenotype: {phenotype}")
        for phenotype in after_set:
            logging.debug(f"✅ Retained phenotype: {phenotype}")

    def get_unique_genes(self):
        self.log_before()
        seen = set()
        unique = []
        for item in self.entries:
            key = (
                item.chromosome, item.genomic_position_start,
                item.genomic_position_end, item.mim_number,
                item.approved_gene_symbol, item.entrez_gene_id, item.ensembl_gene_id
            )
            if key not in seen:
                seen.add(key)
                unique.append(item)
        self.entries = unique
        self.log_after()
        return self

    def filter_with_ids(self):
        self.log_before()
        self.entries = [
            item for item in self.entries
            if len(item.entrez_gene_id) > 0 or len(item.ensembl_gene_id)>0
        ]
        self.log_after()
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

    def log_before(self):
        self.log("⬇️ Before")

    def log_after(self):
        self.log("⬆️ After")

    def log(self, tense: str):
        name = self.get_calling_functions_name()
        length = len(self.entries)
        log.info(f"{tense} '{name}' length of entries is {length}")

    def get_calling_functions_name(self) -> str:
        frame = inspect.currentframe()
        # go back to the original caller
        caller_frame = frame.f_back.f_back.f_back
        return caller_frame.f_code.co_name
