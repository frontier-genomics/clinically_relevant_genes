#!/bin/bash

coverage run --source=./src --branch -m pytest
coverage report
coverage lcov -o coverage.xml
coverage html