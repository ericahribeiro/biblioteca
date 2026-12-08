import mysql.connector

import banco
from cruds.emprestimos import crud_emprestimos
from cruds.livros import crud_livros
from cruds.simples import crud_simples
from cruds.usuarios import crud_usuarios
from tela import menu


def main():
    try:
        banco.conectar()
    except mysql.connector.Error as erro:
        print(f"Não foi possível conectar ao banco: {erro.msg}")
        print("Confira se o MySQL está ligado, se o script biblioteca.sql foi executado")
        print("e se o usuário e a senha no arquivo .env estão corretos.")
        return

    while True:
        opcao = menu("SISTEMA DA BIBLIOTECA", [("1", "Livros"), ("2", "Autores"), ("3", "Gêneros"),
                                               ("4", "Usuários"), ("5", "Empréstimos"), ("0", "Sair")])
        if opcao == "1":
            crud_livros()
        elif opcao == "2":
            crud_simples("AUTOR", "AUTORES")
        elif opcao == "3":
            crud_simples("GENERO", "GÊNEROS")
        elif opcao == "4":
            crud_usuarios()
        elif opcao == "5":
            crud_emprestimos()
        elif opcao == "0":
            banco.fechar()
            print("Até logo!")
            return
        else:
            print("  Opção inválida.")


if __name__ == "__main__":
    main()
