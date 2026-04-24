CREATE DATABASE IF NOT EXISTS datalake_db;

USE datalake_db;

CREATE TABLE IF NOT EXISTS fato_vendas (
    id INT,
    produto VARCHAR(50),
    preco FLOAT,
    quantidade INT,
    valor_total FLOAT
);