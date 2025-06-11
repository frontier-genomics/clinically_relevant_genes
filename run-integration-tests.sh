#!/bin/bash

set -e

docker build --target=tests -t clinicially_relevant_genes:integration-tests .
docker run clinicially_relevant_genes:integration-tests bash -c "python -m pytest"