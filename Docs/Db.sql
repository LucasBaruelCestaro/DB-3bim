CREATE DATABASE IF NOT EXISTS ashasha;
USE ashasha;

CREATE TABLE IF NOT EXISTS tipo_deficiencia (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tipo VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS usuario (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    idade INT NOT NULL,
    id_tipo_deficiencia INT NOT NULL,
    FOREIGN KEY (id_tipo_deficiencia) REFERENCES tipo_deficiencia(id)
);

INSERT INTO tipo_deficiencia (tipo) VALUES
('Visual'),
('Auditiva'),
('Motora'),
('Intelectual'),
('Múltipla');