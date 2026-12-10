#!/bin/bash

set -e
if [ ! -f config/app_config.yaml ]; then
    cp config/app_config_sample.yaml config/app_config.yaml
fi 

python3 -m pipenv install

./database/create_database.sh
./database/create_tables.sh

python3 -m pipenv run python src/main.py config/app_config.yaml
