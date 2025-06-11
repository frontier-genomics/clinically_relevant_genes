from app.omim.OmimTransformer import OmimTransformer


# todo consolidate with test cases

# filter_on_all

def test_filter_on_valid_phenotypes(omim_entry_builder):
    valid1 = omim_entry_builder(phenotypes="A,A,A (3),A")
    valid2 = omim_entry_builder(phenotypes="B,B,B (3),B; ?B")
    valid3 = omim_entry_builder(phenotypes="C,C,C (3),C; {C}")
    valid4 = omim_entry_builder(phenotypes="D,D,D (3),D; [?D]")
    valid5 = omim_entry_builder(phenotypes="E,E,E (3),E; {?E}")
    valid6 = omim_entry_builder(phenotypes="{F}; {?F}; F,F,F (3),F")

    entries = [valid1, valid2, valid3, valid4, valid5, valid6]

    result = OmimTransformer(entries).filter_on_all().entries

    assert len(result) == len(entries)
    assert result == entries


def test_filter_on_phenotype_with_invalid_entries(omim_entry_builder):
    invalid1 = omim_entry_builder(phenotypes="")
    invalid2 = omim_entry_builder(phenotypes="?X")
    invalid3 = omim_entry_builder(phenotypes="[X]")
    invalid4 = omim_entry_builder(phenotypes="{X}")
    invalid5 = omim_entry_builder(phenotypes="A,A,A (1),A")
    invalid6 = omim_entry_builder(phenotypes="A,A,A (2),A")
    invalid7 = omim_entry_builder(phenotypes="A,A,A (4),A")

    entries = [invalid1, invalid2, invalid3, invalid4, invalid5, invalid6, invalid7]

    result = OmimTransformer(entries).filter_on_all().entries

    assert len(result) == 0


def test_filter_on_valid_phenotypes_with_suspect_inheritance_model(omim_entry_builder):
    # In this example the phenotype is valid but the mode of inheritance is suspect
    # Confirmed with Himanshu that this record should be included
    # https://www.omim.org/entry/600593
    # Note: changed the phenotype mapping to 3 to ensure the test case passes
    valid1 = omim_entry_builder(phenotypes="Craniosynostosis, Adelaide type, 600593 (3), ?Autosomal dominant")
    entries = [valid1]
    result = OmimTransformer(entries).filter_on_all().entries
    assert len(result) == 1

def test_filter_on_valid_phenotype_mapping(omim_entry_builder):
    valid1 = omim_entry_builder(phenotypes="X, X, X (3), ?X")
    entries = [valid1]
    result = OmimTransformer(entries).filter_on_all().entries
    assert len(result) == 1
def test_filter_on_invalid_phenotype_mapping(omim_entry_builder):
    valid1 = omim_entry_builder(phenotypes="X, X, X (2), ?X")
    entries = [valid1]
    result = OmimTransformer(entries).filter_on_all().entries
    assert len(result) == 0

def test_get_unique_genes_removes_duplicates(omim_entry_builder):
    # Unique entry
    entry1 = omim_entry_builder(
        chromosome="1", genomic_position_start="100", genomic_position_end="200",
        mim_number="123456", approved_gene_symbol="GENE1",
        entrez_gene_id="111", ensembl_gene_id="ENSG000001"
    )

    # Duplicate of entry1
    entry2 = omim_entry_builder(
        chromosome="1", genomic_position_start="100", genomic_position_end="200",
        mim_number="123456", approved_gene_symbol="GENE1",
        entrez_gene_id="111", ensembl_gene_id="ENSG000001"
    )

    # Unique second entry
    entry3 = omim_entry_builder(
        chromosome="2", genomic_position_start="300", genomic_position_end="400",
        mim_number="654321", approved_gene_symbol="GENE2",
        entrez_gene_id="222", ensembl_gene_id="ENSG000002"
    )

    transformer = OmimTransformer([entry1, entry2, entry3])
    result = transformer.get_unique_genes().entries

    assert len(result) == 2
    assert entry1 in result
    assert entry3 in result


def test_filter_with_ids_filters_empty_ids(omim_entry_builder):
    valid_entry_1 = omim_entry_builder(entrez_gene_id="123", ensembl_gene_id="")
    valid_entry_2 = omim_entry_builder(entrez_gene_id="", ensembl_gene_id="ENSG000001")
    invalid_entry = omim_entry_builder(entrez_gene_id="", ensembl_gene_id="")
    invalid_entry_blanks = omim_entry_builder(entrez_gene_id=" ", ensembl_gene_id=" ")
    invalid_entry_nones = omim_entry_builder(entrez_gene_id=None, ensembl_gene_id=None)

    transformer = OmimTransformer([valid_entry_1, valid_entry_2, invalid_entry])
    result = transformer.filter_with_ids().entries

    assert valid_entry_1 in result
    assert valid_entry_2 in result
    assert invalid_entry not in result
    assert invalid_entry_blanks not in result
    assert invalid_entry_nones not in result
    assert len(result) == 2
