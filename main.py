from db import *
from ui import *

def cadastrar_usuario():
    print_titulo("Cadastro de Novo Usuário")
    nome = entrada("Nome: ")
    idade = int(entrada("Idade: "))

    tipos = obter_tipos_deficiencia()
    mostrar_tipos_deficiencia(tipos)
    id_tipo = int(entrada("Digite o número do tipo de deficiência: "))

    inserir_usuario(nome, idade, id_tipo)
    mostrar_mensagem("Usuário cadastrado com sucesso!\n")

def menu_listar_usuarios():
    print_titulo("Lista de Usuários")
    usuarios = listar_usuarios()
    if usuarios:
        mostrar_tabela(usuarios, ["ID", "Nome", "Idade", "Deficiência"])
    else:
        mostrar_mensagem("Nenhum usuário cadastrado.\n", Fore.RED)

def menu_buscar_por_deficiencia():
    tipos = obter_tipos_deficiencia()
    mostrar_tipos_deficiencia(tipos)
    id_tipo = int(entrada("Digite o número do tipo de deficiência para buscar: "))
    tipo_nome = next((t[1] for t in tipos if t[0] == id_tipo), "Desconhecido")
    usuarios = buscar_usuarios_por_deficiencia(id_tipo)
    print_titulo(f"Usuários com deficiência '{tipo_nome}'")
    if usuarios:
        mostrar_tabela(usuarios, ["ID", "Nome", "Idade"])
    else:
        mostrar_mensagem("Nenhum usuário encontrado para este tipo de deficiência.\n", Fore.RED)

def main():
    while True:
        print_menu()
        opcao = entrada("Escolha uma opção: ")
        if opcao == '1':
            cadastrar_usuario()
        elif opcao == '2':
            menu_listar_usuarios()
        elif opcao == '3':
            menu_buscar_por_deficiencia()
        elif opcao == '0':
            mostrar_mensagem("Saindo...", Fore.CYAN)
            break
        else:
            mostrar_mensagem("Opção inválida!\n", Fore.RED)

if __name__ == "__main__":
    main()