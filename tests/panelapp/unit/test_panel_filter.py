from panelapp.panels.PanelDto import PanelDto
from panelapp.panels.PanelFilter import PanelFilter

def test_filters_are_not_case_sensitive():
    # arrange
    filters = ['APPLE']
    filter = PanelFilter(filters)
    panels = [PanelDto(1,'apple','x','1','2023-10-01T00:00:00Z')]
    expected = []
    
    # act
    actual = filter.filter(panels)
    
    # assert
    assert actual == expected

def test_filters_can_be_made_precise():
    # arrange
    # '^' and '$' has been used to detect the beginning and the end of the text
    filters = ['^apple$']
    filter = PanelFilter(filters)
    a = PanelDto(1,'apple','x','1','2023-10-01T00:00:00Z')
    b = PanelDto(2,'pine_apple_and_banana','x','1','2023-10-01T00:00:00Z')
    panels = [a,b]
    expected = [b]
    
    # act
    actual = filter.filter(panels)

    # assert
    assert actual == expected

def test_a_list_with_a_single_item_can_be_filtered_until_empty():
    # arrange
    filters = ['apple']
    filter = PanelFilter(filters)
    panels = [PanelDto(1,'apple','x','1','2023-10-01T00:00:00Z')]
    expected = []
    
    # act
    actual = filter.filter(panels)
    
    # assert
    assert actual == expected

def test_a_list_with_multiple_items_can_be_filtered_partially():
    # arrange
    filters = ['apple']
    filter = PanelFilter(filters)
    a = PanelDto(1,'apple','x','1','2023-10-01T00:00:00Z')
    b = PanelDto(2,'banana','x','1','2023-10-01T00:00:00Z')
    panels = [a,b]
    expected = [b]
    
    # act
    actual = filter.filter(panels)
    
    # assert
    assert actual == expected


def test_a_list_with_multiple_items_can_be_filtered_until_empty():
    filters = ['apple', 'banana']
    filter = PanelFilter(filters)
    a = PanelDto(1,'apple','x','1','2023-10-01T00:00:00Z')
    b = PanelDto(2,'banana','x','1','2023-10-01T00:00:00Z')
    panels = [a,b]
    expected = []
    
    # act
    actual = filter.filter(panels)
    
    # assert
    assert actual == expected
