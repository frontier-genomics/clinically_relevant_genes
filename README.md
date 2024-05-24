# GENEie Clinically Relevant Genes

This tool produces a list of Clinically Relevant Genes.

To do this it:
- Downloads a list of `panels` from a PanelApp Api Endpoint. 
- These panels are then filtered using a configurable set of criteria
- The `genes` associated with these `panels` are then downloaded, while applying a `confidence filter`. 
- These `genes` are then further filtered using a configurable set of criteria
- A distinct list of these `Clinically Relevant Genes` is then produced.


![Flow](docs/flow.svg)


[!NOTE]
This tool is configured to use the `Genomics England PanelApp` which is self-described as `A crowdsourcing tool to allow gene panels to be shared, downloaded, viewed and evaluated by the Scientific Community`

- [https://panelapp.genomicsengland.co.uk](https://panelapp.genomicsengland.co.uk)
- [https://panelapp.genomicsengland.co.uk/api/v1/](https://panelapp.genomicsengland.co.uk/api/v1/)

## Development Environment
This repository contains a devcontainer configuration file [devcontainer.json](/.devcontainer/devcontainer.json). Opening this repository in VS Code and then opening the folder in a container will ensure a consistant development environment.

## Configuration
The panel app api endpoint, exclusion criteria and other configuration options are present in [config.py](./src/panelapp/config.py)


## Executing in a python environment

- To execute the `snakemake` process run the below command. 
```sh
snakemake --cores 1
```

- To execute the tests using `pytest`
```sh
python -m pytest
```

- Generate a code coverage report
```sh
coverage run --source=./src --branch -m pytest
coverage report
coverage lcov -o coverage.xml
coverage html
```

## Executing in a docker environment

- To run in docker
```sh
./run-in-docker.sh
``` 

- To run tests in docker
```sh
./run-unit-tests.sh
./run-integration-tests.sh
``` 
