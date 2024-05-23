class Config:
    BASE_URL = "https://panelapp.genomicsengland.co.uk"
    
    # Expression used to filter panels
    EXCLUDE_PANELS = ['susceptibility','predisposition','covid','additional','viral']
    
    # Expression used to filter genes
    EXCLUDE_GENES = ['Other - please specifiy in evaluation comments', 'Unknown']
    
    # Minimum Confidence Level
    CONFIDENCE_LEVEL = 3
