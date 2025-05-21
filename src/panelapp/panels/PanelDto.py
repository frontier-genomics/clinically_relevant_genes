class PanelDto:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    @staticmethod
    def parse(json):
        id = json['id']
        name = json['name']
        return PanelDto(id, name)