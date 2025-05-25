#!/bin/bash

set -e

docker build . -t genes
docker run --rm -v "/$(pwd)/results:/app/results" genes