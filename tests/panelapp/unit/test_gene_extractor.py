from panelapp.genes.GeneDto import GeneDto
from panelapp.genes.GeneExtractor import GeneExtractor

def test_distinct_names_when_all_values_are_distinct(gene_dto_factory):
    #arrange
    genes = [
        gene_dto_factory(gene_symbol="name1"),
        gene_dto_factory(gene_symbol="name2"),
        gene_dto_factory(gene_symbol="name3")
    ]
    expected = ['name1','name2','name3']
    
    # act
    actual = GeneExtractor.get_distinct_names(genes)
    
    # assert
    assert actual == expected
    
def test_distinct_names_when_one_value_is_repeated(gene_dto_factory):
    #arrange
    genes = [
        gene_dto_factory(gene_symbol="name1"),
        gene_dto_factory(gene_symbol="name1"),
        gene_dto_factory(gene_symbol="name1")
    ]
    expected = ['name1']
    
    # act
    actual = GeneExtractor.get_distinct_names(genes)
    
    # assert
    assert actual == expected
    
def test_distinct_names_when_two_values_are_repeated(gene_dto_factory):
    # arrange
    genes = [
        gene_dto_factory(gene_symbol="name1"),
        gene_dto_factory(gene_symbol="name1"),
        gene_dto_factory(gene_symbol="name2"),
        gene_dto_factory(gene_symbol="name2")
    ]
    expected = ['name1', 'name2']

    # act
    actual = GeneExtractor.get_distinct_names(genes)

    # assert
    assert actual == expected
    
