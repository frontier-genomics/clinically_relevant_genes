import os
from .OmimDto import OmimDto
from .OmimFileHandler import OmimFileHandler
from app.common.config import Config

class OmimApi:
    def __init__(self, config:Config, input_file: str):
        self.config = config
        self.input_file = input_file

    def transform(self) -> list[OmimDto]:
        input_file = self.input_file
        output_file = os.path.join(self.config.WORK_DIR, "omim_cleaned.tsv")
        
        omim_dtos:list[OmimDto] = (
            OmimFileHandler(input_file, output_file)
            .clean()
            .read()
            .to_transformer()
            .filter_on_phenotype()
            .get_unique_genes()
            .filter_with_ids()
            .to_dtos()
        )
        return omim_dtos
    
