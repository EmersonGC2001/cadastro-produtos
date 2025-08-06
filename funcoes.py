from banco_dados.banco import salvar_produto_sqlite, buscar_produtos_com_id, excluir_produto_sqlite
import time

def cadastrar_produto():
    produto = input('Digite o nome do produto que deseja cadastrar: ').upper()
    try:
        preco = float(input('Digite o preço do produto: '))
        qnt_estoque = int(input('Digite a quantidade em estoque: '))
        vlt_total_estoque = preco * qnt_estoque

        dados = {
            'produto': produto,
            'preco': preco,
            'qnt_estoque': qnt_estoque,
            'vlt_total_estoque': vlt_total_estoque
        }

        salvar_produto_sqlite(dados)
        print('Carregando...')
        time.sleep(1)
        print('✅ Produto salvo no banco de dados com sucesso!\n')
        return dados

    except ValueError:
        print('❌ Digite valores válidos.\n')
        return None


def exibir_produtos_do_banco():
    produtos = buscar_produtos_com_id()
    if not produtos:
        print('Carregando...')
        time.sleep(1)
        print("⚠️ Nenhum produto cadastrado.")
        return

    print('\n📋 Produtos cadastrados:')
    for p in produtos:
        print(f"ID: {p['id']} | Produto: {p['produto']} | Preço: R$ {p['preco']:.2f} | Estoque: {p['qnt_estoque']} | Total: R$ {p['vlt_total_estoque']:.2f}")
        print('-' * 100)
    print()


def excluir_produto_do_banco():
    produtos = buscar_produtos_com_id()
    if not produtos:
        print('Carregando...')
        time.sleep(1)
        print("⚠️ Nenhum produto no banco.")
        return

    print("\n🗑️ Produtos disponíveis para exclusão:")
    for p in produtos:
        print(f"ID: {p['id']} | Produto: {p['produto']} | Quantidade: {p['qnt_estoque']}")

    try:
        id_excluir = int(input("Digite o ID do produto que deseja excluir: "))
        excluir_produto_sqlite(id_excluir)
        print('Carregando...')
        print()
        time.sleep(1)
        print(f"✅ Produto com ID {id_excluir} excluído com sucesso!\n")
    except ValueError:
        print("❌ ID inválido.")
