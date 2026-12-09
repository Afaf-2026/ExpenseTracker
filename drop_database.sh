#!/bin/bash

/Applications/MAMP/Library/bin/mysql80/bin/mysql \
    -u root \
    -proot \
    -P 8889 \
    -h 127.0.0.1 \
    -e "DROP DATABASE IF EXISTS expenses;"