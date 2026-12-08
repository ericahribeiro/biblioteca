
from banco import consultar, executar
from entrada import ler_texto, ler_inteiro, confirmar
from tela import menu, mostrar_tabela

SQL_LIVROS = """
    SELECT L.id, L.titulo, L.ano, L.edicao, G.nome,
           GROUP_CONCAT(A.nome ORDER BY A.nome SEPARATOR ', ') AS autores
    FROM LIVRO L
    JOIN GENERO G ON G.id = L.idGENERO
    LEFT JOIN Escreve E ON E.idLIVRO = L.id
    LEFT JOIN AUTOR A   ON A.id = E.idAUTOR
"""
CABECALHO_LIVROS = ["ID", "Título", "Ano", "Edição", "Gênero", "Autores"]


def listar_livros(filtro="", parametros=()):
    sql = SQL_LIVROS + filtro + " GROUP BY L.id, L.titulo, L.ano, L.edicao, G.nome ORDER BY L.titulo"
    mostrar_tabela(CABECALHO_LIVROS, consultar(sql, parametros))


def escolher_genero(atual=None):
    mostrar_tabela(["ID", "Gênero"], consultar("SELECT id, nome FROM GENERO ORDER BY nome"))
    return ler_inteiro("ID do gênero", atual)


def escolher_autores():
    mostrar_tabela(["ID", "Autor"], consultar("SELECT id, nome FROM AUTOR ORDER BY nome"))
    while True:
        texto = ler_texto("IDs dos autores, separados por vírgula")
        try:
            return sorted({int(parte) for parte in texto.split(",")})
        except ValueError:
            print("  Use apenas números separados por vírgula. Ex.: 1, 3")


def salvar_autores(id_livro, ids_autores):
    executar("DELETE FROM Escreve WHERE idLIVRO = %s", (id_livro,), avisar_se_nada=False)
    for id_autor in ids_autores:
        executar("INSERT INTO Escreve (idAUTOR, idLIVRO) VALUES (%s, %s)", (id_autor, id_livro))


def buscar_livros():
    opcao = menu("BUSCAR LIVROS", [("1", "Por título"), ("2", "Por autor"), ("3", "Por gênero"),
                                   ("0", "Voltar")])
    campos = {"1": ("L2.titulo", "Título"), "2": ("A2.nome", "Autor"), "3": ("G2.nome", "Gênero")}
    if opcao not in campos:
        return
    coluna, rotulo = campos[opcao]
    termo = ler_texto(f"{rotulo} (ou parte dele)")
    filtro = f"""
        WHERE L.id IN (
            SELECT L2.id
            FROM LIVRO L2
            JOIN GENERO G2 ON G2.id = L2.idGENERO
            LEFT JOIN Escreve E2 ON E2.idLIVRO = L2.id
            LEFT JOIN AUTOR A2   ON A2.id = E2.idAUTOR
            WHERE {coluna} LIKE %s
        )"""
    listar_livros(filtro, (f"%{termo}%",))


def crud_livros():
    while True:
        opcao = menu("LIVROS", [("1", "Listar"), ("2", "Buscar"), ("3", "Cadastrar"),
                                ("4", "Alterar"), ("5", "Excluir"), ("0", "Voltar")])
        if opcao == "1":
            listar_livros()
        elif opcao == "2":
            buscar_livros()
        elif opcao == "3":
            titulo = ler_texto("Título")
            ano = ler_inteiro("Ano", obrigatorio=False)
            edicao = ler_inteiro("Edição", obrigatorio=False)
            id_genero = escolher_genero()
            ids_autores = escolher_autores()
            id_livro = executar("INSERT INTO LIVRO (titulo, ano, edicao, idGENERO) VALUES (%s, %s, %s, %s)",
                                (titulo, ano, edicao, id_genero))
            if id_livro:
                salvar_autores(id_livro, ids_autores)
                print("  Livro cadastrado.")
        elif opcao == "4":
            id_ = ler_inteiro("ID do livro")
            linha = consultar("SELECT titulo, ano, edicao, idGENERO FROM LIVRO WHERE id = %s", (id_,))
            if not linha:
                print("  Livro não encontrado.")
                continue
            titulo_atual, ano_atual, edicao_atual, genero_atual = linha[0]
            titulo = ler_texto("Título", titulo_atual)
            ano = ler_inteiro("Ano", ano_atual)
            edicao = ler_inteiro("Edição", edicao_atual)
            id_genero = escolher_genero(genero_atual)
            if executar("UPDATE LIVRO SET titulo = %s, ano = %s, edicao = %s, idGENERO = %s WHERE id = %s",
                        (titulo, ano, edicao, id_genero, id_)):
                if confirmar("Alterar também os autores?"):
                    salvar_autores(id_, escolher_autores())
                print("  Livro alterado.")
        elif opcao == "5":
            id_ = ler_inteiro("ID do livro")
            if consultar("SELECT 1 FROM EMPRESTIMO WHERE idLIVRO = %s", (id_,)):
                print("  Não é possível excluir: o livro tem empréstimos registrados.")
                continue
            if confirmar("Confirma a exclusão?"):
                # primeiro apaga a ligação N:N, depois o livro
                executar("DELETE FROM Escreve WHERE idLIVRO = %s", (id_,), avisar_se_nada=False)
                if executar("DELETE FROM LIVRO WHERE id = %s", (id_,)):
                    print("  Livro excluído.")
        elif opcao == "0":
            return
