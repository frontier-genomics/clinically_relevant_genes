from app.common.config import Config
from app.omim.OmimApi import OmimApi


def test_api_coverage():  
    config: Config = Config()
    api: OmimApi = OmimApi(config, "test_omim_api_coverage.tsv")