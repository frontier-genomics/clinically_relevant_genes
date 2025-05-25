#!/bin/bash

set -e

docker build --target=tests -t genes:unit-tests .
docker run genes:unit-tests bash -c "python -m pytest"