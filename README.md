# GENEie Clinically Relevant Genes

## API Endpoints

### Panel App

- [https://panelapp.genomicsengland.co.uk](https://panelapp.genomicsengland.co.uk)
- [https://panelapp.genomicsengland.co.uk/api/v1/](https://panelapp.genomicsengland.co.uk/api/v1/)

## Configuration
- [config.py](./src/config.py)

## Docker

- run in docker
```sh
./run.sh
``` 

- run tests in docker
```sh
./run-unit-tests.sh
./run-integration-tests.sh
``` 

## Python     

- run app
```sh
snakemake --cores 1
```

- test
```sh
python -m pytest
```
