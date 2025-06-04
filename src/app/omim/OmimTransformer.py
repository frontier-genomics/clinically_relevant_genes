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
        log.info("Filtering on all criteria")
        (self.filter_on_having_phenotype()
            .filter_on_provisional_phenotype()
            .filter_on_nondisease_phenotype()
            .filter_on_susceptibility_phenotype())
        return self

    def filter_on_having_phenotype(self):
        self.log_before()

        kept_entries = []
        removed_entries = []

        for item in self.entries:
            if item.phenotypes and len(item.phenotypes.strip()) > 0:
                kept_entries.append(item)
            else:
                removed_entries.append(item)

        for item in removed_entries:
            logging.debug(f"❌ Removed due to missing phenotype: {item}")

        self.entries = kept_entries
        self.log_after()
        return self

    # Braces, "{ }", indicate mutations that contribute to susceptibility to multifactorial disorders (e.g., diabetes, asthma) or to susceptibility to infection (e.g., malaria).
    def filter_on_susceptibility_phenotype(self):
        self.log_before()
        self.filter_on_phenotype_starts_with(['{'])
        self.log_after()
        return self

    # A question mark, "?", before the phenotype name indicates that the relationship between the phenotype and gene is provisional. More details about this relationship are provided in the comment field of the map and in the gene and phenotype OMIM entries.
    def filter_on_provisional_phenotype(self):
        self.log_before()
        self.filter_on_phenotype_starts_with(['?','[?','{?'])
        self.log_after()
        return self

    # Brackets, "[ ]", indicate "nondiseases," mainly genetic variations that lead to apparently abnormal laboratory test values (e.g., dysalbuminemic euthyroidal hyperthyroxinemia).
    def filter_on_nondisease_phenotype(self):
        self.log_before()
        self.filter_on_phenotype_starts_with(['['])
        self.log_after()
        return self

    def filter_on_phenotype_starts_with(self, disallowed_prefixes: list[str]) -> None:
        before = self.entries
        after = [
            item for item in self.entries
            if item.phenotypes.strip() != '' and not any(
                phenotype.strip().startswith(prefix)
                for phenotype in item.phenotypes.split(';')
                for prefix in disallowed_prefixes
            )
        ]
        self.entries = after
        self.log_removed_phenotypes(before, disallowed_prefixes, after)

    def filter_on_phenotype_contains(self, disallowed_prefixes: list[str]) -> None:
        before = self.entries
        after = [
            item for item in self.entries
            if item.phenotypes.strip() != '' and not any(
                prefix in phenotype.strip()
                for phenotype in item.phenotypes.split(';')
                for prefix in disallowed_prefixes
            )
        ]
        self.entries = after
        self.log_removed_phenotypes(before, disallowed_prefixes, after)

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
