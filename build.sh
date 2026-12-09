#!/bin/bash

set -e
python3 -m pipenv install

./database/create_database.sh
./database/create_tables.sh

python3 -m pipenv run python src/main.py