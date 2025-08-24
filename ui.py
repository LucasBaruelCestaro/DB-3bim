from tabulate import tabulate
from colorama import Fore, Style, init

init(autoreset=True)

def print_menu():
    print(Fore.CYAN + Style.BRIGHT + "\n" + "─"*36)
    print(Fore.CYAN + Style.BRIGHT + "{:^36}".format("MENU PRINCIPAL"))
    print(Fore.CYAN + Style.BRIGHT + "─"*36)
    print(Fore.YELLOW + "{:^36}".format("1 - Cadastrar novo usuário"))
    print("{:^36}".format("2 - Listar todos os usuários"))
    print("{:^36}".format("3 - Buscar por tipo de deficiência"))
    print("{:^36}".format("0 - Sair"))
    print("─"*36)

def print_titulo(texto):
    print(Fore.GREEN + Style.BRIGHT + "\n" + "="*36 + '\n')
    print("{:^36}".format(texto))
    print("─"*36)

def mostrar_tabela(linhas, cabecalhos):
    print(tabulate(linhas, headers=cabecalhos, tablefmt="fancy_grid"))
    
def mostrar_mensagem(msg, cor=Fore.GREEN):
    print(cor + Style.BRIGHT + msg)

def entrada(texto):
    return input(Fore.WHITE + Style.BRIGHT + texto)

def mostrar_tipos_deficiencia(tipos):
    print(Fore.MAGENTA + "\nTipos de Deficiência cadastrados:")
    mostrar_tabela(tipos, ["ID", "Tipo"])