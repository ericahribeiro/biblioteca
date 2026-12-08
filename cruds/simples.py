from banco import consultar, executar
from entrada import ler_texto, ler_inteiro, confirmar
from tela import menu, mostrar_tabela


def crud_simples(tabela, titulo):
    while True:
        opcao = menu(titulo, [("1", "Listar"), ("2", "Cadastrar"), ("3", "Alterar"),
                              ("4", "Excluir"), ("0", "Voltar")])
        if opcao == "1":
            mostrar_tabela(["ID", "Nome"], consultar(f"SELECT id, nome FROM {tabela} ORDER BY nome"))
        elif opcao == "2":
            nome = ler_texto("Nome")
            if executar(f"INSERT INTO {tabela} (nome) VALUES (%s)", (nome,)):
                print("  Cadastrado com sucesso.")
        elif opcao == "3":
            id_ = ler_inteiro("ID para alterar")
            linha = consultar(f"SELECT nome FROM {tabela} WHERE id = %s", (id_,))
            if not linha:
                print("  ID não encontrado.")
                continue
            nome = ler_texto("Nome", linha[0][0])
            if executar(f"UPDATE {tabela} SET nome = %s WHERE id = %s", (nome, id_)):
                print("  Alterado com sucesso.")
        elif opcao == "4":
            id_ = ler_inteiro("ID para excluir")
            if confirmar("Confirma a exclusão?") and executar(f"DELETE FROM {tabela} WHERE id = %s", (id_,)):
                print("  Excluído com sucesso.")
        elif opcao == "0":
            return
