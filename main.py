from banco_dados.banco import criar_tabela
from funcoes import cadastrar_produto, exibir_produtos_do_banco, excluir_produto_do_banco
import time

criar_tabela()


print()
print('=' * 60)
print('📦 Sistema de Cadastro de Produtos')
print('=' * 60)

while True:
    print('\nMENU:')
    print('[1] - Cadastrar Produto')
    print('[2] - Exibir Produtos')
    print('[3] - Excluir Produto')
    print('[4] - Sair')
    print('=' * 25)

    try:
        opcao = int(input('Digite a opção desejada: '))

        if opcao == 1:
            cadastrar_produto()
        elif opcao == 2:
            exibir_produtos_do_banco()
        elif opcao == 3:
            excluir_produto_do_banco()
        elif opcao == 4:
            print('Carregando...')
            time.sleep(1)
            print('Sistema encerrado! Até logo!')
            break
        else:
            print('❌ Opção inválida. Tente novamente.')
    except ValueError:
        print('❌ Digite um número válido.')
