
import mysql.connector
from db import conectar, fechar_conexao

from datetime import datetime


def criar_restaurante():
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    nome = input("Nome do restaurante: ").strip()
    if not nome:
        print("Nome inválido.")
        return

    endereco = input("Endereço: ").strip()
    email = input("Email: ").strip()
    senha = input("Senha: ").strip()
    cnpj = input("CNPJ: ").strip()

    try:
        cursor.execute(
            "INSERT INTO tbl_restaurantes (nome_restaurante, endereco_restaurante, email_restaurante, senha_restaurante, CNPJ_restaurante) VALUES (%s, %s, %s, %s, %s)",
            (nome, endereco, email, senha, cnpj),
        )
        conexao.commit()
        print("Restaurante cadastrado com sucesso.")
    except mysql.connector.IntegrityError:
        print("Não foi possível cadastrar o restaurante.")
    cursor.close()
    conexao.close()


def listar_restaurantes():
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    cursor.execute(
        "SELECT id_restaurante, nome_restaurante, endereco_restaurante FROM tbl_restaurantes ORDER BY id_restaurante"
    )
    restaurantes = cursor.fetchall()

    if not restaurantes:
        print("Nenhum restaurante cadastrado")
        cursor.close()
        conexao.close()
        return

    for r in restaurantes:
        print(f" ID: [{r[0]}] | Nome: {r[1]} | Endereço: {r[2]}")

    cursor.close()
    conexao.close()


def buscar_restaurantes_por_nome():
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    nome = input("Nome (parcial): ").strip()
    if not nome:
        print("Nome inválido.")
        return

    cursor.execute(
        "SELECT id_restaurante, nome_restaurante, endereco_restaurante FROM tbl_restaurantes WHERE nome_restaurante LIKE %s",
        (f"%{nome}%",),
    )
    restaurantes = cursor.fetchall()

    if not restaurantes:
        print("Nenhum restaurante encontrado.")
    else:
        for r in restaurantes:
            print(f" ID: [{r[0]}] | Nome: {r[1]} | Endereço: {r[2]}")

    cursor.close()
    conexao.close()


def atualizar_restaurante():
    print("Restaurantes cadastrados:")
    listar_restaurantes()

    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    id_texto = input("ID do restaurante: ").strip()
    if not id_texto.isdigit():
        print("ID inválido.")
        return

    novo_nome = input("Novo nome: ").strip()
    novo_endereco = input("Novo endereço: ").strip()

    if not novo_nome or not novo_endereco:
        print("Dados inválidos.")
        return

    cursor.execute(
        "UPDATE tbl_restaurantes SET nome_restaurante = %s, endereco_restaurante = %s WHERE id_restaurante = %s",
        (novo_nome, novo_endereco, int(id_texto)),
    )
    conexao.commit()

    if cursor.rowcount == 0:
        print("Restaurante não encontrado.")
    else:
        print("Restaurante atualizado com sucesso.")
    cursor.close()
    conexao.close()


def excluir_restaurante():
    print("Restaurantes cadastrados:")
    listar_restaurantes()

    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    id_texto = input("ID do restaurante: ").strip()
    if not id_texto.isdigit():
        print("ID inválido.")
        return

    try:
        cursor.execute("DELETE FROM tbl_restaurantes WHERE id_restaurante = %s", (int(id_texto),))
        conexao.commit()

        if cursor.rowcount == 0:
            print("Restaurante não encontrado.")
        else:
            print("Restaurante removido com sucesso.")
    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Erro: {erro}")

    cursor.close()
    conexao.close()



def criar_categoria():
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    print("Categorias cadastradas:")
    listar_categorias()

    nome = input("Nome da categoria: ").strip()
    if not nome:
        print("Nome inválido.")
        return

    try:
        cursor.execute("INSERT INTO tbl_categoria (nome_categoria) VALUES (%s)", (nome,))
        conexao.commit()
        print("Categoria cadastrada com sucesso.")
    except mysql.connector.IntegrityError:
        print("Não foi possível cadastrar a categoria.")
    cursor.close()
    conexao.close()


def listar_categorias():
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    cursor.execute("SELECT id_categoria, nome_categoria FROM tbl_categoria ORDER BY id_categoria")
    categorias = cursor.fetchall()

    if not categorias:
        print("Nenhuma categoria cadastrada")
        cursor.close()
        conexao.close()
        return

    for c in categorias:
        print(f" ID: [{c[0]}] | Nome: {c[1]}")

    cursor.close()
    conexao.close()




def criar_produto(id_restaurante):
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    print("Produtos cadastrados:")
    listar_produtos(id_restaurante)

    descricao = input("Descrição do produto: ").strip()
    if not descricao:
        print("Descrição inválida.")
        return

    preco = input("Preço: ").strip().replace(",", ".")
    if not preco:
        print("Preço inválido.")
        return

    estoque_input = input("Em estoque? (s/n): ").strip().lower()
    estoque = 1 if estoque_input.startswith("s") else 0

    print("Categorias disponíveis:")
    listar_categorias()
    fk_categoria = input("ID da categoria: ").strip()
    if not fk_categoria.isdigit():
        print("Categoria inválida.")
        return

    try:
        cursor.execute(
            "INSERT INTO tbl_produtos (descricao_produto, preco_produto, estoque_produto, fk_categoria, fk_restaurante) VALUES (%s, %s, %s, %s, %s)",
            (descricao, preco, estoque, int(fk_categoria), id_restaurante),
        )
        conexao.commit()
        print("Produto cadastrado com sucesso.")
    except mysql.connector.IntegrityError:
        print("Não foi possível cadastrar o produto.")
    cursor.close()
    conexao.close()


def listar_produtos(id_restaurante):
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    cursor.execute(
        """SELECT p.id_produto, p.descricao_produto, p.preco_produto, p.estoque_produto, c.nome_categoria
           FROM tbl_produtos p
           LEFT JOIN tbl_categoria c ON c.id_categoria = p.fk_categoria
           WHERE fk_restaurante = %s
           ORDER BY p.id_produto""",
           (id_restaurante,)
    )
    produtos = cursor.fetchall()

    if not produtos:
        print("Nenhum produto cadastrado")
        cursor.close()
        conexao.close()
        return

    for p in produtos:
        estoque_str = "em estoque" if p[3] else "indisponível"
        print(f" ID: [{p[0]}] | Descrição: {p[1]} | Preço: R$ {p[2]} | {estoque_str} | Categoria: {p[4]}")

    cursor.close()
    conexao.close()


def atualizar_produto(id_restaurante):
    print("Produtos cadastrados:")
    listar_produtos(id_restaurante)

    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    id_texto = input("ID do produto: ").strip()
    if not id_texto.isdigit():
        print("ID inválido.")
        return

    nova_descricao = input("Nova descrição: ").strip()
    if not nova_descricao:
        print("Descrição inválida.")
        return

    novo_preco = input("Novo preço: ").strip().replace(",", ".")
    if not novo_preco:
        print("Preço inválido.")
        return

    estoque_input = input("Em estoque? (s/n): ").strip().lower()
    novo_estoque = 1 if estoque_input.startswith("s") else 0

    print("Categorias disponíveis:")
    listar_categorias()
    fk_categoria = input("ID da categoria: ").strip()
    if not fk_categoria.isdigit():
        print("Categoria inválida.")
        return

    cursor.execute(
        "UPDATE tbl_produtos SET descricao_produto = %s, preco_produto = %s, estoque_produto = %s, fk_categoria = %s WHERE id_produto = %s AND fk_restaurante = %s",
        (nova_descricao, novo_preco, novo_estoque, int(fk_categoria), int(id_texto), id_restaurante),
    )
    conexao.commit()

    if cursor.rowcount == 0:
        print("Produto não encontrado.")
    else:
        print("Dados do produto atualizados com sucesso.")
    cursor.close()
    conexao.close()


def excluir_produto(id_restaurante):
    print("Produtos cadastrados:")
    listar_produtos(id_restaurante)

    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    id_texto = input("ID do produto: ").strip()
    if not id_texto.isdigit():
        print("ID inválido.")
        return

    try:
        cursor.execute(
            "SELECT id_pedido_produto FROM tbl_produtos_pedido WHERE fk_produto = %s",
            (int(id_texto),),
        )
        vinculos = cursor.fetchall()
        if vinculos:
            print("O produto possui pedidos vinculados e não pode ser excluído.")
            cursor.close()
            conexao.close()
            return

        cursor.execute("DELETE FROM tbl_produtos WHERE id_produto = %s", (int(id_texto),))
        conexao.commit()

        if cursor.rowcount == 0:
            print("Produto não encontrado.")
        else:
            print("Produto removido com sucesso.")
    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Erro: {erro}")

    cursor.close()
    conexao.close()


def criar_entregador():

    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    nome = input("Nome do entregador: ").strip()
    if not nome:
        print("Nome inválido.")
        return

    email = input("Email: ").strip()
    senha = input("Senha: ").strip()
    cpf = input("CPF: ").strip()
    placa = input("Placa do veículo: ").strip()
    tipo = input("Tipo do veículo (moto/carro/bike): ").strip()

    try:
        cursor.execute(
            """INSERT INTO tbl_entregadores
               (nome_entregador, email_entregador, senha_entregador, cpf_entregador, placa_veiculo, tipo_veiculo)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (nome, email, senha, cpf, placa, tipo),
        )
        conexao.commit()
        print("Entregador cadastrado com sucesso.")
    except mysql.connector.IntegrityError:
        print("Não foi possível cadastrar o entregador.")
    cursor.close()
    conexao.close()


def listar_entregadores():

    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    cursor.execute(
        """SELECT e.id_entregador, e.nome_entregador, e.placa_veiculo, e.tipo_veiculo, r.nome_restaurante
           FROM tbl_entregadores e
           LEFT JOIN tbl_restaurantes r ON r.id_restaurante = e.fk_restaurante
           ORDER BY e.id_entregador"""
    )
    entregadores = cursor.fetchall()

    if not entregadores:
        print("Nenhum entregador cadastrado")
        cursor.close()
        conexao.close()
        return

    for e in entregadores:
        rest = e[4] if e[4] else "sem restaurante"
        print(f" ID: [{e[0]}] | Nome: {e[1]} | Placa: {e[2]} | Veículo: {e[3]} | Restaurante: {rest}")

    cursor.close()
    conexao.close()


def atualizar_entregador():
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    id_texto = input("ID do entregador: ").strip()
    if not id_texto.isdigit():
        print("ID inválido.")
        return

    novo_nome = input("Novo nome: ").strip()
    nova_placa = input("Nova placa: ").strip()
    novo_tipo = input("Novo tipo de veículo: ").strip()

    if not novo_nome:
        print("Nome inválido.")
        return

    cursor.execute(
        "UPDATE tbl_entregadores SET nome_entregador = %s, placa_veiculo = %s, tipo_veiculo = %s WHERE id_entregador = %s",
        (novo_nome, nova_placa, novo_tipo, int(id_texto)),
    )
    conexao.commit()

    if cursor.rowcount == 0:
        print("Entregador não encontrado.")
    else:
        print("Dados do entregador atualizados com sucesso.")
    cursor.close()
    conexao.close()


def escolher_restaurante_entregador():

    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    id_entregador = input("ID do entregador: ").strip()
    if not id_entregador.isdigit():
        print("ID inválido.")
        return

    print("Restaurantes disponíveis:")
    listar_restaurantes()

    id_restaurante = input("ID do restaurante: ").strip()
    if not id_restaurante.isdigit():
        print("ID inválido.")
        return

    cursor.execute(
        "UPDATE tbl_entregadores SET fk_restaurante = %s WHERE id_entregador = %s",
        (int(id_restaurante), int(id_entregador)),
    )
    conexao.commit()

    if cursor.rowcount == 0:
        print("Entregador não encontrado.")
    else:
        print("Restaurante vinculado com sucesso.")
    cursor.close()
    conexao.close()


def excluir_entregador():

    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    id_texto = input("ID do entregador: ").strip()
    if not id_texto.isdigit():
        print("ID inválido.")
        return

    try:
        cursor.execute("DELETE FROM tbl_entregadores WHERE id_entregador = %s", (int(id_texto),))
        conexao.commit()

        if cursor.rowcount == 0:
            print("Entregador não encontrado.")
        else:
            print("Entregador removido com sucesso.")
    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Erro: {erro}")

    cursor.close()
    conexao.close()


def criar_pedido_com_itens():
    conexao = conectar()

    if not conexao:
        print("Erro ao conectar.")
        return

    cursor = conexao.cursor()

    try:
        print("Clientes cadastrados:")
        cursor.execute("SELECT id_cliente, nome_cliente FROM tbl_cliente ORDER BY id_cliente")
        for c in cursor.fetchall():
            print(f" ID: [{c[0]}] | Nome: {c[1]}")

        id_cliente = int(input("ID do cliente: "))

        print("Restaurantes cadastrados:")
        listar_restaurantes()
        id_restaurante = int(input("ID do restaurante: "))

        desconto_input = input("Desconto do pedido (0 se nenhum): ").strip().replace(",", ".")
        try:
            desconto = float(desconto_input) if desconto_input else 0.0
        except ValueError:
            desconto = 0.0

        data_pedido = datetime.now()

        cursor.execute(
            "INSERT INTO tbl_pedido (fk_restaurante, fk_cliente, data_pedido, desconto_pedido, valor_final) VALUES (%s, %s, %s, %s, %s)",
            (id_restaurante, id_cliente, data_pedido, desconto, 0),
        )

        id_pedido = cursor.lastrowid
        total_pedido = 0

        while True:
            print("Produtos cadastrados: ")
            listar_produtos(id_restaurante)

            id_produto = input("ID do produto: ").strip()
            if not id_produto.isdigit():
                print("ID inválido.")
                continue

            quantidade_input = input("Quantidade: ").strip()
            try:
                quantidade = int(quantidade_input)
                if quantidade <= 0:
                    print("Quantidade inválida.")
                    continue
            except ValueError:
                print("Digite uma quantidade válida.")
                continue

            cursor.execute("SELECT preco_produto FROM tbl_produtos WHERE id_produto = %s", (id_produto,))
            produto = cursor.fetchone()

            if not produto:
                print("Produto não encontrado.")
                continue

            valor_unidade = float(produto[0])
            valor_total = valor_unidade * quantidade
            total_pedido += valor_total

            cursor.execute(
                """INSERT INTO tbl_produtos_pedido
                   (fk_pedido, fk_produto, quantidade, valor_unidade, valor_total)
                   VALUES (%s, %s, %s, %s, %s)""",
                (id_pedido, id_produto, quantidade, valor_unidade, valor_total),
            )

            continuar = input("Adicionar mais itens? (s/n): ").lower()
            if continuar != "s":
                break

        valor_final = total_pedido - desconto

        cursor.execute(
            "UPDATE tbl_pedido SET valor_final = %s WHERE id_pedido = %s",
            (valor_final, id_pedido),
        )

        conexao.commit()

        print("\nPedido criado com sucesso!")
        print(f"ID do pedido: {id_pedido}")
        print(f"Total do pedido: R$ {valor_final:.2f}")

    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Erro: {erro}")
    except ValueError:
        print("Entrada inválida.")

    cursor.close()
    conexao.close()
    return


def listar_pedidos_completos():
    conexao = conectar()
    cursor = conexao.cursor()

    sql = """SELECT
        p.id_pedido,
        c.nome_cliente,
        r.nome_restaurante,
        pr.descricao_produto,
        pp.quantidade,
        pp.valor_unidade,
        pp.valor_total,
        p.data_pedido,
        p.valor_final
    FROM tbl_pedido p
    INNER JOIN tbl_cliente c ON c.id_cliente = p.fk_cliente
    INNER JOIN tbl_restaurantes r ON r.id_restaurante = p.fk_restaurante
    INNER JOIN tbl_produtos_pedido pp ON pp.fk_pedido = p.id_pedido
    INNER JOIN tbl_produtos pr ON pr.id_produto = pp.fk_produto
    ORDER BY p.id_pedido"""

    cursor.execute(sql)
    pedidos = cursor.fetchall()

    if not pedidos:
        print("Nenhum pedido cadastrado.")
        cursor.close()
        conexao.close()
        return

    for pe in pedidos:
        print(
            f"Pedido #{pe[0]} | Cliente: {pe[1]} | Restaurante: {pe[2]} | "
            f"Produto: {pe[3]} | Qtd: {pe[4]} | "
            f"Valor unit.: R$ {pe[5]:.2f} | Valor item: R$ {pe[6]:.2f} | "
            f"Data: {pe[7]} | Valor final: R$ {pe[8]:.2f}"
        )

    cursor.close()
    conexao.close()


def atualizar_pedido_e_itens():
    print("Pedidos cadastrados:")
    listar_pedidos_completos()

    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar.")
        return

    try:
        id_pedido = input("ID do pedido: ").strip()
        if not id_pedido.isdigit():
            print("ID inválido.")
            return

        novo_valor = input("Novo valor final do pedido: ").strip().replace(",", ".")
        try:
            novo_valor = float(novo_valor)
        except ValueError:
            print("Valor inválido.")
            return

        cursor.execute("UPDATE tbl_pedido SET valor_final = %s WHERE id_pedido = %s", (novo_valor, id_pedido))

        cursor.execute(
            "SELECT fk_produto, quantidade FROM tbl_produtos_pedido WHERE fk_pedido = %s",
            (id_pedido,),
        )
        itens = cursor.fetchall()

        for item in itens:
            id_produto = item[0]
            qtd_atual = item[1]

            print(f"Produto ID {id_produto} - Quantidade atual: {qtd_atual}")
            nova_qtd = input("Nova quantidade (enter p/ manter): ").strip()

            if nova_qtd == "":
                continue
            if not nova_qtd.isdigit():
                print("Quantidade inválida, ignorando item.")
                continue

            nova_qtd = int(nova_qtd)

            cursor.execute(
                """UPDATE tbl_produtos_pedido
                   SET quantidade = %s, valor_total = valor_unidade * %s
                   WHERE fk_pedido = %s AND fk_produto = %s""",
                (nova_qtd, nova_qtd, id_pedido, id_produto),
            )

        conexao.commit()
        print("Pedido atualizado com sucesso!")

    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Erro: {erro}")

    cursor.close()
    conexao.close()


def excluir_pedido():
    conexao = conectar()

    if not conexao:
        print("Erro ao conectar.")
        return

    cursor = conexao.cursor()

    try:
        id_pedido = input("ID do pedido para excluir: ").strip()
        if not id_pedido.isdigit():
            print("ID inválido.")
            return

        cursor.execute("DELETE FROM tbl_produtos_pedido WHERE fk_pedido = %s", (id_pedido,))
        cursor.execute("DELETE FROM tbl_pedido WHERE id_pedido = %s", (id_pedido,))

        conexao.commit()
        print("Pedido excluído com sucesso!")

    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Erro: {erro}")

    cursor.close()
    conexao.close()
    return
