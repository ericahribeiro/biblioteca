
SET NAMES utf8mb4;

DROP DATABASE IF EXISTS biblioteca;
CREATE DATABASE biblioteca CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE biblioteca;

CREATE TABLE AUTOR (
    id   INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL
);

CREATE TABLE GENERO (
    id   INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE USUARIO (
    id       INT PRIMARY KEY AUTO_INCREMENT,
    nome     VARCHAR(100) NOT NULL,
    email    VARCHAR(100) NOT NULL UNIQUE,
    telefone VARCHAR(20)
);


CREATE TABLE LIVRO (
    id       INT PRIMARY KEY AUTO_INCREMENT,
    titulo   VARCHAR(150) NOT NULL,
    ano      INT CHECK (ano > 0),
    edicao   INT CHECK (edicao > 0),
    idGENERO INT NOT NULL,
    FOREIGN KEY (idGENERO) REFERENCES GENERO (id)
);

CREATE TABLE Escreve (
    idAUTOR INT NOT NULL,
    idLIVRO INT NOT NULL,
    PRIMARY KEY (idAUTOR, idLIVRO),
    FOREIGN KEY (idAUTOR) REFERENCES AUTOR (id),
    FOREIGN KEY (idLIVRO) REFERENCES LIVRO (id)
);

CREATE TABLE EMPRESTIMO (
    id              INT PRIMARY KEY AUTO_INCREMENT,
    idLIVRO         INT NOT NULL,
    idUSUARIO       INT NOT NULL,
    data_emprestimo DATE NOT NULL DEFAULT (CURRENT_DATE),
    data_prevista   DATE NOT NULL,
    data_devolucao  DATE,
    CHECK (data_prevista >= data_emprestimo),
    FOREIGN KEY (idLIVRO)   REFERENCES LIVRO (id),
    FOREIGN KEY (idUSUARIO) REFERENCES USUARIO (id)
);


INSERT INTO GENERO (nome) VALUES
    ('Romance'), ('Ficção Científica'), ('Fantasia');

INSERT INTO AUTOR (nome) VALUES
    ('Machado de Assis'), ('George Orwell'), ('Neil Gaiman'), ('Terry Pratchett');

INSERT INTO LIVRO (titulo, ano, edicao, idGENERO) VALUES
    ('Dom Casmurro', 1899, 1, 1),
    ('1984', 1949, 3, 2),
    ('Belas Maldições', 1990, 2, 3);

INSERT INTO Escreve (idAUTOR, idLIVRO) VALUES
    (1, 1), (2, 2), (3, 3), (4, 3);

INSERT INTO USUARIO (nome, email, telefone) VALUES
    ('Ana Souza', 'ana@email.com', '(11) 91234-5678'),
    ('Bruno Lima', 'bruno@email.com', '(21) 99876-5432');

INSERT INTO EMPRESTIMO (idLIVRO, idUSUARIO, data_emprestimo, data_prevista, data_devolucao) VALUES
    (1, 1, '2026-11-20', '2026-11-27', '2026-11-26'),  -- devolvido no prazo
    (2, 2, '2026-11-25', '2026-12-02', NULL),          -- em aberto e atrasado
    (3, 1, '2026-12-05', '2026-12-12', NULL);          -- em aberto, no prazo

o
SELECT L.titulo, A.nome AS autor, G.nome AS genero
FROM LIVRO L
JOIN Escreve E ON E.idLIVRO = L.id
JOIN AUTOR A   ON A.id = E.idAUTOR
JOIN GENERO G  ON G.id = L.idGENERO;

SELECT U.nome AS usuario, L.titulo, M.data_prevista,
       GREATEST(DATEDIFF(CURRENT_DATE, M.data_prevista), 0) AS dias_atrasados
FROM EMPRESTIMO M
JOIN USUARIO U ON U.id = M.idUSUARIO
JOIN LIVRO L   ON L.id = M.idLIVRO
WHERE M.data_devolucao IS NULL;
