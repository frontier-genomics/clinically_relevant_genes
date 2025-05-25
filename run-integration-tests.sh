#!/bin/bash

set -e

docker build --target=tests -t genes:integration-tests .
docker run genes:integration-tests bash -c "python -m pytest"