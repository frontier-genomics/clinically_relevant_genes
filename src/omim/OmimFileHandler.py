import csv
import logging
import os
from datetime import datetime

from .OmimEntry import OmimEntry
from .OmimTransformer import OmimTransformer

log = logging.getLogger(__name__)

class OmimFileHandler:
    def __init__(self, input_file: str, output_file: str):
        self.input_file = input_file
        self.output_file = output_file
        self.entries: list[OmimEntry] = []

    def clean(self):
        date_accessed = datetime.fromtimestamp(os.path.getmtime(self.input_file))
        log.info(f"Reading from {self.input_file} cached at {date_accessed}")
        with open(self.input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        cleaned = []
        i = 1
        for line in lines:
            if line.lstrip().startswith('#'):
                logging.debug("Skipping line: %s: %s", i, line.strip())
            else:
                cleaned.append(line)
            i = i + 1
        with open(self.output_file, 'w', encoding='utf-8') as f:
            f.writelines(cleaned)

        return self

    def read(self):
        required_fields = list(OmimEntry.__annotations__.keys())
        with open(self.output_file, newline="", encoding="utf-8") as f:
            reader = csv.reader(f, delimiter="\t")
            self.entries = []

            for i, row in enumerate(reader):
                if len(row) != len(required_fields):
                    raise ValueError(f"Row {i} has {len(row)} columns, expected {len(required_fields)}: {row}")

                entry_data = dict(zip(required_fields, row))

                self.entries.append(OmimEntry(**entry_data))

        if not self.entries:
            raise ValueError(f"No rows found in file {self.output_file}")
        return self

    def to_transformer(self) -> 'OmimTransformer':
        return OmimTransformer(self.entries)
