import mysql.connector
from db import conectar, fechar_conexao

from crud import (
    # Restaurantes
    criar_restaurante, listar_restaurantes, buscar_restaurantes_por_nome,
    atualizar_restaurante, excluir_restaurante,
    # Categorias
    criar_categoria, listar_categorias,
    # Produtos
    criar_produto, listar_produtos, atualizar_produto, excluir_produto,
    # Entregadores
    criar_entregador, listar_entregadores, atualizar_entregador,
    escolher_restaurante_entregador, excluir_entregador,
    # Pedidos
    criar_pedido_com_itens, listar_pedidos_completos,
    atualizar_pedido_e_itens, excluir_pedido,
)



def cadastrar_cliente():
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return

    nome = input("Nome do cliente: ").strip()
    if not nome:
        print("Nome inválido.")
        return

    email = input("Email: ").strip()
    if not email:
        print("Email inválido.")
        return

    senha = input("Senha: ").strip()
    if not senha:
        print("Senha inválida.")
        return

    cpf = input("CPF: ").strip()

    try:
        cursor.execute(
            "INSERT INTO tbl_cliente (nome_cliente, email_cliente, senha_cliente, cpf_cliente) VALUES (%s, %s, %s, %s)",
            (nome, email, senha, cpf),
        )
        conexao.commit()
        print("Cliente cadastrado com sucesso.")
    except mysql.connector.IntegrityError:
        print("Não foi possível cadastrar o cliente.")

    cursor.close()
    conexao.close()


def login_cliente():
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return None

    email = input("Email: ").strip()
    senha = input("Senha: ").strip()

    cursor.execute(
        "SELECT id_cliente, nome_cliente, email_cliente, cpf_cliente FROM tbl_cliente WHERE email_cliente = %s AND senha_cliente = %s",
        (email, senha),
    )
    cliente = cursor.fetchone()

    cursor.close()
    conexao.close()

    if not cliente:
        print("Credenciais inválidas.")
        return None

    print(f"Bem-vindo(a), {cliente[1]}!")
    return cliente




def cadastrar_restaurante():
    criar_restaurante()


def login_restaurante():
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return None

    email = input("Email: ").strip()
    senha = input("Senha: ").strip()

    cursor.execute(
        "SELECT id_restaurante, nome_restaurante, email_restaurante, CNPJ_restaurante FROM tbl_restaurantes WHERE email_restaurante = %s AND senha_restaurante = %s",
        (email, senha),
    )
    restaurante = cursor.fetchone()

    cursor.close()
    conexao.close()

    if not restaurante:
        print("Credenciais inválidas.")
        return None

    print(f"Bem-vindo(a), {restaurante[1]}!")
    return restaurante


def cadastrar_entregador():
    criar_entregador()


def login_entregador():
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar")
        return None

    email = input("Email: ").strip()
    senha = input("Senha: ").strip()

    cursor.execute(
        "SELECT id_entregador, nome_entregador, email_entregador, placa_veiculo, tipo_veiculo, fk_restaurante FROM tbl_entregadores WHERE email_entregador = %s AND senha_entregador = %s",
        (email, senha),
    )
    entregador = cursor.fetchone()

    cursor.close()
    conexao.close()

    if not entregador:
        print("Credenciais inválidas.")
        return None

    print(f"Bem-vindo(a), {entregador[1]}!")
    return entregador


def fazer_pedido_cliente(cliente):
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar.")
        return

    try:
        print("Restaurantes cadastrados:")
        listar_restaurantes()
        id_restaurante = int(input("ID do restaurante: "))

        from datetime import datetime
        data_pedido = datetime.now()

        cursor.execute(
            "INSERT INTO tbl_pedido (fk_restaurante, fk_cliente, data_pedido, desconto_pedido, valor_final) VALUES (%s, %s, %s, %s, %s)",
            (id_restaurante, cliente[0], data_pedido, 0, 0),
        )

        id_pedido = cursor.lastrowid
        total_pedido = 0

        while True:
            print("Produtos disponíveis:")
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

        cursor.execute(
            "UPDATE tbl_pedido SET valor_final = %s WHERE id_pedido = %s",
            (total_pedido, id_pedido),
        )
        conexao.commit()

        print(f"\nPedido #{id_pedido} criado com sucesso! Total: R$ {total_pedido:.2f}")

    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Erro: {erro}")
    except ValueError:
        print("Entrada inválida.")

    cursor.close()
    conexao.close()


def listar_meus_pedidos(cliente):
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar.")
        return

    cursor.execute(
        """SELECT p.id_pedido, r.nome_restaurante, p.data_pedido, p.valor_final
           FROM tbl_pedido p
           INNER JOIN tbl_restaurantes r ON r.id_restaurante = p.fk_restaurante
           WHERE p.fk_cliente = %s
           ORDER BY p.id_pedido""",
        (cliente[0],),
    )
    pedidos = cursor.fetchall()

    if not pedidos:
        print("Nenhum pedido encontrado.")
    else:
        for pe in pedidos:
            print(f" Pedido #{pe[0]} | Restaurante: {pe[1]} | Data: {pe[2]} | Valor: R$ {pe[3]:.2f}")

    cursor.close()
    conexao.close()


def menu_cliente(cliente):
    opcoes = {
        "1": ("Buscar restaurante por nome", buscar_restaurantes_por_nome),
        "2": ("Listar todos os restaurantes", listar_restaurantes),
        "3": ("Fazer um pedido", lambda: fazer_pedido_cliente(cliente)),
        "4": ("Meus pedidos", lambda: listar_meus_pedidos(cliente)),
    }

    while True:
        print(f"\n=== Cliente: {cliente[1]} ===")
        for codigo, (descricao, _) in opcoes.items():
            print(f"{codigo} - {descricao}")
        print("0 - Sair")

        escolha = input("Escolha uma opção: ").strip()
        if escolha == "0":
            print("Saindo da conta.")
            break

        if escolha in opcoes:
            descricao, funcao = opcoes[escolha]
            print(f"\nSelecionado: {descricao}")
            funcao()
        else:
            print("Opção inválida. Tente novamente.")


def menu_restaurante(restaurante):
    id_restaurante = restaurante[0]
    opcoes = {
        "1": ("Listar produtos", lambda: listar_produtos(id_restaurante)),
        "2": ("Cadastrar produto", lambda: criar_produto(id_restaurante)),
        "3": ("Atualizar produto", lambda: atualizar_produto(id_restaurante)),
        "4": ("Excluir produto", lambda: excluir_produto(id_restaurante)),
        "5": ("Listar categorias", listar_categorias),
        "6": ("Criar categoria", criar_categoria),
        "7": ("Atualizar dados do restaurante", atualizar_restaurante),
        "8": ("Listar pedidos", listar_pedidos_completos),
    }

    while True:
        print(f"\n=== Restaurante: {restaurante[1]} ===")
        for codigo, (descricao, _) in opcoes.items():
            print(f"{codigo} - {descricao}")
        print("0 - Sair")

        escolha = input("Escolha uma opção: ").strip()
        if escolha == "0":
            print("Saindo da conta.")
            break

        if escolha in opcoes:
            descricao, funcao = opcoes[escolha]
            print(f"\nSelecionado: {descricao}")
            funcao()
        else:
            print("Opção inválida. Tente novamente.")


def listar_restaurantes_precisando_motoboy():
    conexao = conectar()
    cursor = conexao.cursor()

    if not conexao:
        print("Erro ao conectar.")
        return

    cursor.execute(
        """SELECT DISTINCT r.id_restaurante, r.nome_restaurante, r.endereco_restaurante,
                  COUNT(p.id_pedido) AS qt_pedidos
           FROM tbl_restaurantes r
           INNER JOIN tbl_pedido p ON p.fk_restaurante = r.id_restaurante
           GROUP BY r.id_restaurante, r.nome_restaurante, r.endereco_restaurante
           ORDER BY qt_pedidos DESC"""
    )
    restaurantes = cursor.fetchall()

    if not restaurantes:
        print("Nenhum restaurante precisando de motoboy no momento.")
    else:
        for r in restaurantes:
            print(f" ID: [{r[0]}] | {r[1]} | {r[2]} | Pedidos pendentes: {r[3]}")

    cursor.close()
    conexao.close()


def menu_entregador(entregador):
    opcoes = {
        "1": ("Restaurantes precisando de motoboy", listar_restaurantes_precisando_motoboy),
        "2": ("Escolher / trocar restaurante", escolher_restaurante_entregador),
        "3": ("Atualizar meus dados", atualizar_entregador),
    }

    while True:
        print(f"\n=== Entregador: {entregador[1]} ===")
        for codigo, (descricao, _) in opcoes.items():
            print(f"{codigo} - {descricao}")
        print("0 - Sair")

        escolha = input("Escolha uma opção: ").strip()
        if escolha == "0":
            print("Saindo da conta.")
            break

        if escolha in opcoes:
            descricao, funcao = opcoes[escolha]
            print(f"\nSelecionado: {descricao}")
            funcao()
        else:
            print("Opção inválida. Tente novamente.")


def fluxo_cliente():
    print("\n--- Acesso Cliente ---")
    print("1 - Login")
    print("2 - Cadastrar")
    print("0 - Voltar")
    op = input("Escolha uma opção: ").strip()

    if op == "1":
        cliente = login_cliente()
        if cliente:
            menu_cliente(cliente)
    elif op == "2":
        cadastrar_cliente()
    elif op == "0":
        return
    else:
        print("Opção inválida.")


def fluxo_restaurante():
    print("\n--- Acesso Restaurante ---")
    print("1 - Login")
    print("2 - Cadastrar")
    print("0 - Voltar")
    op = input("Escolha uma opção: ").strip()

    if op == "1":
        restaurante = login_restaurante()
        if restaurante:
            menu_restaurante(restaurante)
    elif op == "2":
        cadastrar_restaurante()
    elif op == "0":
        return
    else:
        print("Opção inválida.")


def fluxo_entregador():
    print("\n--- Acesso Entregador ---")
    print("1 - Login")
    print("2 - Cadastrar")
    print("0 - Voltar")
    op = input("Escolha uma opção: ").strip()

    if op == "1":
        entregador = login_entregador()
        if entregador:
            menu_entregador(entregador)
    elif op == "2":
        cadastrar_entregador()
    elif op == "0":
        return
    else:
        print("Opção inválida.")


def menu():
    opcoes = {
        "1": ("Entrar como Cliente", fluxo_cliente),
        "2": ("Entrar como Restaurante", fluxo_restaurante),
        "3": ("Entrar como Entregador (Motoboy)", fluxo_entregador),
    }

    while True:
        print("\n=== TOGO! DELIVERY ===")
        for codigo, (descricao, _) in opcoes.items():
            print(f"{codigo} - {descricao}")
        print("0 - Sair")

        escolha = input("Escolha uma opção: ").strip()

        if escolha == "0":
            print("Encerrando o sistema. Até logo!")
            break

        if escolha in opcoes:
            descricao, funcao = opcoes[escolha]
            print(f"\nSelecionado: {descricao}")
            funcao()
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
