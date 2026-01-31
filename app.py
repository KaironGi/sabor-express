import os

restaurantes = [{'Nome': 'Kaishi Sushi','Categoria': 'Japonês', 'Ativo': False},
                {'Nome': 'Madero', 'Categoria': 'Restaurante Geral', 'Ativo': True},
                {'Nome': 'OutBack', 'Categoria': 'Restaurante-Bar', 'Ativo': True}]

def exibir_subtitulo(texto):
    """ Essa função exibe o sub-titulo com formatação de *"""

    limpar_terminal()

    linha = '*' * (len(texto))

    print(linha)

    print(texto)

    print(linha)

    print()

def voltar_ao_menu():
    """Função responsavel por voltar ao menu principal do sistema"""

    input("\nAperte uma tecla para voltar ao menu principal: ")

    main()

def limpar_terminal():
    """Limpa o terminal antes de entrar em alguma opção de escolha"""

    os.system('cls')

def exibir_nome_programa():
    """Função que exibe o nome do sistema"""

    print("""
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░
    """)    

def exibir_opcoes():
    """Exibe as opções de escolha. Cada opção entra em uma nova função"""

    print("1- Cadastrar Restaurante")

    print("2- Listar Restaurantes")

    print("3- Alternar estado do Restaurante")

    print("4- Sair\n")

def alternar_estado_do_restaurante():
    """Alterna o estado do restaurante entre ATIVO e DESATIVADO"""

    limpar_terminal()

    exibir_subtitulo("""
    ▄▀█ █░░ ▀█▀ █▀▀ █▀█ ▄▀█ █▀█   █▀ ▀█▀ ▄▀█ ▀█▀ █░█ █▀
    █▀█ █▄▄ ░█░ ██▄ █▀▄ █▀█ █▀▄   ▄█ ░█░ █▀█ ░█░ █▄█ ▄█
    """)

    nome_restaurante = input("Informe o nome do restaurante que deseja alterar o status: ")

    restaurante_encontrado = False

    for restaurante in restaurantes:

        if nome_restaurante == restaurante['Nome']:

            restaurante_encontrado = True

            restaurante ['Ativo'] = not restaurante ['Ativo']

            mensagem = f"\nO restaurante {nome_restaurante} foi ativado com sucesso" if restaurante['Ativo'] else f"\nO restaurante {nome_restaurante} foi desativado com sucesso."

            print(mensagem)

    if not restaurante_encontrado:
        print('O restaurante não foi encontrado.')
            
    voltar_ao_menu()

def finalizar_app():
     """Finaliza o sistema"""
     
     limpar_terminal()

     exibir_subtitulo("Encerrando...")

def opcao_invalida():
    """Alerta quando uma opção inválida é escolhida"""
    
    print("Opção inválida.\n")
    
    voltar_ao_menu()

def cadastrar_novo_restaurante():
    """Realiza o cadastro de um novo restaurante"""    

    limpar_terminal()

    exibir_subtitulo("""
    █▀▀ ▄▀█ █▀▄ ▄▀█ █▀ ▀█▀ █▀█ █▀█   █▀▄ █▀▀    █▀█ █▀▀ █▀ ▀█▀ ▄▀█ █░█ █▀█ ▄▀█ █▄░█ ▀█▀ █▀▀ █▀
    █▄▄ █▀█ █▄▀ █▀█ ▄█ ░█░ █▀▄ █▄█   █▄▀ ██▄    █▀▄ ██▄ ▄█ ░█░ █▀█ █▄█ █▀▄ █▀█ █░▀█ ░█░ ██▄ ▄█
    """)

    nome_restaurante = input("Digite o nome do Restaurante: ")

    categoria = input(f"Digite o nome da categoria do restaurante {nome_restaurante}: ")

    dados_do_restaurante = {'Nome': nome_restaurante, 'Categoria': categoria, 'Ativo': False}

    restaurantes.append(dados_do_restaurante)

    print(f"O restaurante {nome_restaurante} foi cadastrado com sucesso!\n")

    voltar_ao_menu()

def listar_restaurante():
    """Exibe a lista dos restaurante completa"""

    limpar_terminal()

    exibir_subtitulo("""
    █░░ █ █▀ ▀█▀ ▄▀█   █▀▄ █▀█ █▀   █▀█ █▀▀ █▀ ▀█▀ ▄▀█ █░█ █▀█ ▄▀█ █▄░█ ▀█▀ █▀▀ █▀
    █▄▄ █ ▄█ ░█░ █▀█   █▄▀ █▄█ ▄█   █▀▄ ██▄ ▄█ ░█░ █▀█ █▄█ █▀▄ █▀█ █░▀█ ░█░ ██▄ ▄█  
    """)

    print(f"{"Nome do Restaurante".ljust(22)} | {"Categoria".ljust(20)} | {"Situação"}")

    for restaurante in restaurantes:

        nome_restaurante = restaurante ['Nome']

        categoria = restaurante ['Categoria']

        ativo = 'Ativado' if restaurante ['Ativo'] else 'Desativado'

        print(f'\n- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')

    voltar_ao_menu()
    
def escolher_opcao():
    """Escolhe a opção no menu e transfere para a função responsavel"""

    try:

        opcao_escolhida = int(input("Escolha uma opção: "))

        if opcao_escolhida == 1:

            cadastrar_novo_restaurante()

        elif opcao_escolhida == 2:

            listar_restaurante()

        elif opcao_escolhida == 3:

            alternar_estado_do_restaurante()

        elif opcao_escolhida == 4:

            finalizar_app()

        else:

            opcao_invalida()

    except:

        opcao_invalida()

def main():
    """É o main"""

    limpar_terminal()

    exibir_nome_programa()

    exibir_opcoes()

    escolher_opcao()

if __name__ == '__main__':
    main()