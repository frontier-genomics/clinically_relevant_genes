# GENEie Clinically Relevant Genes

This tool produces a list of Clinically Relevant Genes.

To do this it:
- Downloads a list of `panels` from a PanelApp Api Endpoint. 
- These panels are then filtered using a configurable set of criteria
- The `genes` associated with these `panels` are then downloaded, while applying a `confidence filter`. 
- These `genes` are then further filtered using a configurable set of criteria
- A distinct list of these `Clinically Relevant Genes` is then produced.

![Flow](docs/flow.svg)

## Credits

Credit to the `Genomics England PanelApp`

> A crowdsourcing tool to allow gene panels to be shared, downloaded, viewed and evaluated by the Scientific Community [https://panelapp.genomicsengland.co.uk](https://panelapp.genomicsengland.co.uk)

## Configuration
- The panel app api endpoint, exclusion criteria and other configuration options are present in [config.py](./src/panelapp/config.py)
- The python path needs to contain the src folder as per the devcontainer configuration

## Executing in a python environment

- To execute the `snakemake` process run the below command. 
```sh
snakemake --delete-all-output --cores 1
snakemake --cores 4
```

- To execute the equivalent without snakemake
```sh
python -m app.cli
```

- The log level can be configured via the `LOG_LEVEL` env var
```sh
LOG_LEVEL=DEBUG python -m app.cli
LOG_LEVEL=INFO python -m app.cli
```


- To execute the tests using `pytest`
```sh
pytest
# or 
python -m pytest
```

- Generate a code coverage report
```sh
coverage run --source=./src --branch -m pytest
coverage report
coverage lcov -o coverage.xml
coverage html
```
- Show coverage in vscode
- press Ctrl+Shift+P → Coverage Gutters: Display Coverage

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


## Development Environment
This repository contains a devcontainer configuration file [devcontainer.json](/.devcontainer/devcontainer.json). Opening this repository in VS Code and then opening the folder in a container will ensure a consistant development environment.
