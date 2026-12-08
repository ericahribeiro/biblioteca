
from datetime import date

from banco import consultar, executar
from cruds.livros import listar_livros
from entrada import ler_inteiro, ler_data, confirmar
from tela import menu, mostrar_tabela

SQL_EMPRESTIMOS = """
    SELECT M.id, U.nome, L.titulo, M.data_emprestimo, M.data_prevista, M.data_devolucao,
           CASE
               WHEN M.data_devolucao IS NULL
                   THEN GREATEST(DATEDIFF(CURRENT_DATE, M.data_prevista), 0)
               ELSE GREATEST(DATEDIFF(M.data_devolucao, M.data_prevista), 0)
           END AS dias_atrasados
    FROM EMPRESTIMO M
    JOIN USUARIO U ON U.id = M.idUSUARIO
    JOIN LIVRO L   ON L.id = M.idLIVRO
"""
CABECALHO_EMPRESTIMOS = ["ID", "Usuário", "Livro", "Emprestado", "Prevista", "Devolvido", "Dias atraso"]


def listar_emprestimos(filtro=""):
    mostrar_tabela(CABECALHO_EMPRESTIMOS,
                   consultar(SQL_EMPRESTIMOS + filtro + " ORDER BY M.data_emprestimo DESC"))


def crud_emprestimos():
    while True:
        opcao = menu("EMPRÉSTIMOS", [("1", "Listar todos"), ("2", "Listar em aberto"),
                                     ("3", "Listar atrasados"), ("4", "Registrar empréstimo"),
                                     ("5", "Registrar devolução"), ("6", "Alterar data prevista"),
                                     ("7", "Excluir"), ("0", "Voltar")])
        if opcao == "1":
            listar_emprestimos()
        elif opcao == "2":
            listar_emprestimos(" WHERE M.data_devolucao IS NULL")
        elif opcao == "3":
            listar_emprestimos(" WHERE M.data_devolucao IS NULL AND M.data_prevista < CURRENT_DATE")
        elif opcao == "4":
            mostrar_tabela(["ID", "Usuário"], consultar("SELECT id, nome FROM USUARIO ORDER BY nome"))
            id_usuario = ler_inteiro("ID do usuário")
            listar_livros()
            id_livro = ler_inteiro("ID do livro")
            if consultar("SELECT 1 FROM EMPRESTIMO WHERE idLIVRO = %s AND data_devolucao IS NULL", (id_livro,)):
                print("  Esse livro já está emprestado.")
                continue
            data_prevista = ler_data("Data prevista de devolução")
            if data_prevista < date.today():
                print("  A data prevista não pode ser anterior a hoje.")
                continue
            if executar("INSERT INTO EMPRESTIMO (idLIVRO, idUSUARIO, data_emprestimo, data_prevista) "
                        "VALUES (%s, %s, %s, %s)", (id_livro, id_usuario, date.today(), data_prevista)):
                print("  Empréstimo registrado.")
        elif opcao == "5":
            listar_emprestimos(" WHERE M.data_devolucao IS NULL")
            id_ = ler_inteiro("ID do empréstimo")
            if executar("UPDATE EMPRESTIMO SET data_devolucao = %s WHERE id = %s AND data_devolucao IS NULL",
                        (date.today(), id_)):
                print("  Devolução registrada.")
        elif opcao == "6":
            id_ = ler_inteiro("ID do empréstimo")
            linha = consultar("SELECT data_prevista FROM EMPRESTIMO WHERE id = %s", (id_,))
            if not linha:
                print("  Empréstimo não encontrado.")
                continue
            nova = ler_data("Nova data prevista", linha[0][0])
            if executar("UPDATE EMPRESTIMO SET data_prevista = %s WHERE id = %s", (nova, id_)):
                print("  Data alterada.")
        elif opcao == "7":
            id_ = ler_inteiro("ID do empréstimo")
            if confirmar("Confirma a exclusão?") and executar("DELETE FROM EMPRESTIMO WHERE id = %s", (id_,)):
                print("  Empréstimo excluído.")
        elif opcao == "0":
            return
