from banco import consultar, executar
from entrada import ler_texto, ler_inteiro, confirmar
from tela import menu, mostrar_tabela

def crud_usuarios():
    while True:
        opcao = menu("USUÁRIOS", [("1", "Listar"), ("2", "Cadastrar"), ("3", "Alterar"),
                                  ("4", "Excluir"), ("0", "Voltar")])
        if opcao == "1":
            mostrar_tabela(["ID", "Nome", "Email", "Telefone"],
                           consultar("SELECT id, nome, email, telefone FROM USUARIO ORDER BY nome"))
        elif opcao == "2":
            nome = ler_texto("Nome")
            email = ler_texto("Email")
            telefone = ler_texto("Telefone (opcional)", obrigatorio=False)
            if executar("INSERT INTO USUARIO (nome, email, telefone) VALUES (%s, %s, %s)",
                        (nome, email, telefone)):
                print("  Usuário cadastrado.")
        elif opcao == "3":
            id_ = ler_inteiro("ID do usuário")
            linha = consultar("SELECT nome, email, telefone FROM USUARIO WHERE id = %s", (id_,))
            if not linha:
                print("  Usuário não encontrado.")
                continue
            nome_atual, email_atual, telefone_atual = linha[0]
            nome = ler_texto("Nome", nome_atual)
            email = ler_texto("Email", email_atual)
            telefone = ler_texto("Telefone", telefone_atual or "", obrigatorio=False) or None
            if executar("UPDATE USUARIO SET nome = %s, email = %s, telefone = %s WHERE id = %s",
                        (nome, email, telefone, id_)):
                print("  Usuário alterado.")
        elif opcao == "4":
            id_ = ler_inteiro("ID do usuário")
            if confirmar("Confirma a exclusão?") and executar("DELETE FROM USUARIO WHERE id = %s", (id_,)):
                print("  Usuário excluído.")
        elif opcao == "0":
            return
