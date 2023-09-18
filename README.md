# GENEie Clinically Relevant Genes

## API Endpoints

### Panel App

- [https://panelapp.genomicsengland.co.uk](https://panelapp.genomicsengland.co.uk)
- [https://panelapp.genomicsengland.co.uk/api/v1/](https://panelapp.genomicsengland.co.uk/api/v1/)

## Docker

- run tests
```sh
./run.sh
``` 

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

- run step by step
```sh
# downloads the panels to a csv
python src/download_panels.py

# filter out unwanted panels
python src/filter_panels.py

# download genes from the filtered list of panels
python src/download_genes.py

# filter out unwanted genes
python src/filter_genes.py
```

- test
```sh
python -m pytest
```
