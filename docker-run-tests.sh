#!/bin/sh

set -e

docker build --target=tests -t genes:tests .
docker run genes:tests bash -c "python -m pytest"