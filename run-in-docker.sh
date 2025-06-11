#!/bin/bash

set -e

docker build . -t clinicially_relevant_genes

docker run \
  --rm \
  -v "/$(pwd)/.cache:/app/.cache" \
  -v "/$(pwd)/files:/app/files" \
  -v "/$(pwd)/results:/app/results" clinicially_relevant_genes