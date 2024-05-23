from src.panelapp.genes import GeneDto,GeneExtractor

def test_distinct_names_when_all_values_are_distinct():
    #arrange
    genes = [
        GeneDto('id1','name1','location1','mode1'),
        GeneDto('id2','name2','location2','mode2'),
        GeneDto('id3','name3','location3','mode3'),
    ]
    expected = ['name1','name2','name3']
    extractor = GeneExtractor()
    
    # act
    actual = extractor.get_distinct_names(genes)
    
    # assert
    assert actual == expected
    
def test_distinct_names_when_one_value_is_repeated():
    #arrange
    genes = [
        GeneDto('id1','name1','location1','mode1'),
        GeneDto('id2','name1','location2','mode2'),
        GeneDto('id3','name1','location3','mode3'),
    ]
    expected = ['name1']
    extractor = GeneExtractor()
    
    # act
    actual = extractor.get_distinct_names(genes)
    
    # assert
    assert actual == expected
    
def test_distinct_names_when_two_values_are_repeated():
    # arrange
    genes = [
        GeneDto('id1', 'name1', 'location1', 'mode1'),
        GeneDto('id2', 'name1', 'location2', 'mode2'),
        GeneDto('id3', 'name2', 'location3', 'mode3'),
        GeneDto('id4', 'name2', 'location4', 'mode4'),
    ]
    expected = ['name1', 'name2']
    extractor = GeneExtractor()

    # act
    actual = extractor.get_distinct_names(genes)

    # assert
    assert actual == expected
    
