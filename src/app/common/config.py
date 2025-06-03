class Config:
    BASE_URL = "https://panelapp.genomicsengland.co.uk"

    # Expression used to filter panels
    EXCLUDE_PANELS = ['susceptibility',
                      'predisposition', 'covid', 'additional', 'viral']

    # Expression used to filter genes
    EXCLUDE_GENES = [
        'Other - please specifiy in evaluation comments', 'Unknown']

    # Confidence Level
    # Per https://prod-media-panelapp.genomicsengland.co.uk/media/files/PanelApp_User_Guide.pdf
    # Genes are uploaded to the PanelApp website to create an initial ‘version 0’ gene panel.
    # Each gene in a version 0 panel will automatically be given an initial level of confidence, based on the number of
    # the 4 sources (Radboud, Illumina, Emory, and UKGTN) that the gene was mentioned in, as indicated by the traffic light system:
    # CONFIDENCE_LEVEL = 3 : High Evidence (Green) - highest level of confidence; a gene from 3 or 4 sources.
    # CONFIDENCE_LEVEL = 2 : Moderate Evidence (Amber) - intermediate; a gene from 2 sources.
    # CONFIDENCE_LEVEL = 1 : Low Evidence (Red) - lowest level of confidence; 1 of the 4 sources or from other sources.
    CONFIDENCE_LEVEL = "3"

    RESULTS_DIR: str = "results"
    WORK_DIR:str = f"{RESULTS_DIR}/work"
