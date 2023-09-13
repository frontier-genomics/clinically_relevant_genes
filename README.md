# GENEie Clinically Relevant Genes

## API Endpoints

### Panel App

- [https://panelapp.genomicsengland.co.uk](https://panelapp.genomicsengland.co.uk)
- [https://panelapp.genomicsengland.co.uk/api/v1/](https://panelapp.genomicsengland.co.uk/api/v1/)

## Docker

- run tests
```sh
./run-unit-tests.sh
./run-integration-tests.sh
``` 

## Python     

- run app
```sh
python src/main.py
```

- export panels
```sh
python src/export_panels_unfiltered.py
```

- export genes
```sh
python src/export_genes_unfiltered.py
```

- test
```sh
python -m pytest
```