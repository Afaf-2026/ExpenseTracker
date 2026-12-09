#!/bin/bash

/Applications/MAMP/Library/bin/mysql80/bin/mysql \
   -u root \
   -proot \
   -P 8889 \
   -h 127.0.0.1 \
   -e "
   CREATE DATABASE IF NOT EXISTS expenses;
   USE expenses;

   CREATE TABLE IF NOT EXISTS categories (
       id INT AUTO_INCREMENT PRIMARY KEY,
       name VARCHAR(50) NOT NULL
   );

   CREATE TABLE IF NOT EXISTS expenses (
   id INT AUTO_INCREMENT PRIMARY KEY, date DATE NOT NULL,
   amount DECIMAL(10,2) NOT NULL, CATEGORY_ID int not null, 
   description VARCHAR(255) NOT NULL,
   FOREIGN KEY (category_id) REFERENCES categories(id)
   );
   "