#!/bin/bash

set -e

MYSQL_CMD="mysql"

if ! command -v mysql >/dev/null 2>&1; then
     MYSQL_CMD="/Applications/MAMP/Library/bin/mysql80/bin/mysql"
     fi

     "$MYSQL_CMD" \
       -u root \
       -proot \
       -P 8889 \
       -h 127.0.0.1 \
       -e "CREATE DATABASE IF NOT EXISTS expenses;"
