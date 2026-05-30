CREATE DATABASE IF NOT EXISTS db_Togo;
USE db_Togo;

CREATE TABLE tbl_cliente(
id_cliente INT PRIMARY KEY AUTO_INCREMENT, 
nome_cliente VARCHAR(100) NOT NULL,
email_cliente VARCHAR(100) NOT NULL,
senha_cliente VARCHAR(100) NOT NULL,
cpf_cliente VARCHAR(20)
);

CREATE TABLE tbl_restaurantes(
id_restaurante INT PRIMARY KEY AUTO_INCREMENT,
nome_restaurante VARCHAR(100) NOT NULL,
endereco_restaurante VARCHAR(200),
email_restaurante VARCHAR (100),
senha_restaurante VARCHAR(100),
CNPJ_restaurante VARCHAR(20) 
);

CREATE TABLE tbl_entregadores(
id_entregador INT PRIMARY KEY AUTO_INCREMENT,
nome_entregador VARCHAR(100) NOT NULL,
email_entregador VARCHAR(100) NOT NULL,
senha_entregador VARCHAR(100) NOT NULL,
cpf_entregador VARCHAR(20),
placa_veiculo VARCHAR(10),
tipo_veiculo VARCHAR(50) NOT NULL,
fk_restaurante INT
);

CREATE TABLE tbl_categoria(
id_categoria INT PRIMARY KEY AUTO_INCREMENT,
nome_categoria VARCHAR(50)
);

CREATE TABLE tbl_produtos(
id_produto INT PRIMARY KEY AUTO_INCREMENT,
descricao_produto VARCHAR(100) NOT NULL,
preco_produto DECIMAL(10,2),
estoque_produto BOOLEAN,
fk_categoria INT,
fk_restaurante INT
);

CREATE TABLE tbl_pedido(
id_pedido INT PRIMARY KEY AUTO_INCREMENT,
fk_restaurante INT,
fk_cliente INT,
data_pedido DATETIME,
desconto_pedido DECIMAL(10,2),
valor_final DECIMAL(10,2)
);

CREATE TABLE tbl_produtos_pedido(
id_pedido_produto INT PRIMARY KEY AUTO_INCREMENT, 
fk_pedido INT,
fk_produto INT,
quantidade INT,
valor_unidade DECIMAL(10,2),
valor_total DECIMAL(10,2)
);






ALTER TABLE tbl_produtos
ADD CONSTRAINT fk_produto_restaurante
FOREIGN KEY(fk_restaurante)
REFERENCES tbl_restaurantes(id_restaurante);

ALTER TABLE tbl_entregadores
ADD CONSTRAINT fk_entregadores_restaurantes
FOREIGN KEY(fk_restaurante)
REFERENCES tbl_restaurantes(id_restaurante);

ALTER TABLE tbl_produtos
ADD CONSTRAINT fk_produtos_categorias
FOREIGN KEY(fk_categoria)
REFERENCES tbl_categoria(id_categoria);

ALTER TABLE tbl_pedido
ADD CONSTRAINT fk_pedido_restaurante
FOREIGN KEY(fk_restaurante)
REFERENCES tbl_restaurantes(id_restaurante);

ALTER TABLE tbl_pedido
ADD CONSTRAINT fk_pedido_cliente
FOREIGN KEY(fk_cliente)
REFERENCES tbl_cliente(id_cliente);

ALTER TABLE tbl_produtos_pedido
ADD CONSTRAINT fk_produtos_pedido_pedido
FOREIGN KEY(fk_pedido)
REFERENCES tbl_pedido(id_pedido);

ALTER TABLE tbl_produtos_pedido
ADD CONSTRAINT fk_produtos_pedido_produto
FOREIGN KEY(fk_produto)
REFERENCES tbl_produtos(id_produto);









INSERT INTO tbl_cliente
(nome_cliente, email_cliente, senha_cliente, cpf_cliente)
VALUES
('João Silva', 'joao@gmail.com', '15468', '111.111.111-11'),
('Maria Souza', 'maria@gmail.com', '11535', '222.222.222-22'),
('Carlos Lima', 'carlos@gmail.com', '16696', '333.333.333-33');


INSERT INTO tbl_categoria
(nome_categoria)
VALUES
('Lanches'),
('Bebidas'),
('Sobremesas');


INSERT INTO tbl_restaurantes
(nome_restaurante, endereco_restaurante, email_restaurante, senha_restaurante, CNPJ_restaurante)
VALUES
('Pizzaria Itália', 'Rua A, 100', 'contato@italia.com', '123456', '11.111.111/0001-11'),
('Burger House', 'Av. Central, 200', 'contato@burger.com', '123456', '22.222.222/0001-22'),
('Doces & Cia', 'Rua B, 300', 'contato@doces.com', '123456', '33.333.333/0001-33');


INSERT INTO tbl_produtos
(descricao_produto, preco_produto, estoque_produto, fk_categoria, fk_restaurante)
VALUES
('X-Burguer', 25.00, TRUE, 1, 2),
('Refrigerante Cola', 8.50, TRUE, 2, 2),
('Pizza Calabresa', 45.00, TRUE, 1, 1),
('Sorvete Chocolate', 12.00, TRUE, 3, 3);


INSERT INTO tbl_entregadores
(nome_entregador, email_entregador, senha_entregador, cpf_entregador, placa_veiculo, tipo_veiculo, fk_restaurante)
VALUES
('Pedro Alves', 'pedro@gmail.com', '123456', '444.444.444-44', 'ABC1D23', 'Moto', 1),
('Lucas Martins', 'lucas@gmail.com', '123456', '555.555.555-55', 'XYZ9K88', 'Carro', 2),
('Ana Paula', 'ana@gmail.com', '123456', '666.666.666-66', NULL, 'Bicicleta', 3);


INSERT INTO tbl_pedido
(fk_restaurante, fk_cliente, data_pedido, desconto_pedido, valor_final)
VALUES
(1, 1, NOW(), 5.00, 40.00),
(2, 2, NOW(), 0.00, 33.50),
(3, 3, NOW(), 2.00, 10.00);


INSERT INTO tbl_produtos_pedido
(fk_pedido, fk_produto, quantidade, valor_unidade, valor_total)
VALUES
(1, 3, 1, 45.00, 45.00),
(2, 1, 1, 25.00, 25.00),
(2, 2, 1, 8.50, 8.50),
(3, 4, 1, 12.00, 12.00);



	