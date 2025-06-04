from app.omim.OmimTransformer import OmimTransformer
# todo consolidate with test cases

# filter_on_all

def test_filter_on_phenotype_with_mixed_entries(omim_entry_builder):
    valid1 = omim_entry_builder(phenotypes="A")
    valid2 = omim_entry_builder(phenotypes="B; ?Uncertain")
    valid3 = omim_entry_builder(phenotypes="C; {Multifactorial2}")
    valid4 = omim_entry_builder(phenotypes="D; [?Uncertain]")
    valid5 = omim_entry_builder(phenotypes="E; {?Uncertain}")

    empty = omim_entry_builder(phenotypes="")
    uncertain = omim_entry_builder(phenotypes="?Uncertain")
    nondisease = omim_entry_builder(phenotypes="[Non-disease]")
    multifactorial = omim_entry_builder(phenotypes="{Multifactorial}")

    entries = [valid1, valid2, valid3,valid4, valid5, empty,uncertain,nondisease,multifactorial]

    result = OmimTransformer(entries).filter_on_all().entries

    assert len(result) == 5
    assert result[0].phenotypes == "A"
    assert result[1].phenotypes == "B; ?Uncertain"
    assert result[2].phenotypes == "C; {Multifactorial2}"
    assert result[3].phenotypes == "D; [?Uncertain]"
    assert result[4].phenotypes == "E; {?Uncertain}"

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