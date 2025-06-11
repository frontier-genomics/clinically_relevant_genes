#!/bin/bash

set -e

docker build --target=tests -t clinicially_relevant_genes:unit-tests .
docker run clinicially_relevant_genes:unit-tests bash -c "python -m pytest"