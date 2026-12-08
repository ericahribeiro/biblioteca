
import mysql.connector
from mysql.connector import errorcode
from mysql.connector.constants import ClientFlag

from config import HOST, USUARIO_BANCO, SENHA_BANCO, NOME_BANCO

_conexao = None


def conectar():
    global _conexao
    _conexao = mysql.connector.connect(
        host=HOST, user=USUARIO_BANCO, password=SENHA_BANCO, database=NOME_BANCO,
        charset="utf8mb4",                     # acentos corretos
        client_flags=[ClientFlag.FOUND_ROWS],  # UPDATE conta a linha mesmo sem mudar valores
    )


def fechar():
    if _conexao is not None:
        _conexao.close()


def consultar(sql, parametros=()):

    cursor = _conexao.cursor()
    cursor.execute(sql, parametros)
    linhas = cursor.fetchall()
    cursor.close()
    return linhas


def executar(sql, parametros=(), avisar_se_nada=True):
    cursor = _conexao.cursor()
    try:
        cursor.execute(sql, parametros)
        _conexao.commit()
        if cursor.rowcount == 0 and avisar_se_nada:
            print("  Nenhum registro encontrado com esse ID.")
        return cursor.lastrowid or cursor.rowcount
    except mysql.connector.Error as erro:
        _conexao.rollback()
        mostrar_erro_do_banco(erro)
        return None
    finally:
        cursor.close()


def mostrar_erro_do_banco(erro):
    if erro.errno == errorcode.ER_DUP_ENTRY:
        print("  Erro: esse valor já está cadastrado (UNIQUE).")
    elif erro.errno == errorcode.ER_ROW_IS_REFERENCED_2:
        print("  Erro: não é possível excluir, existem registros ligados a este (FOREIGN KEY).")
    elif erro.errno == errorcode.ER_NO_REFERENCED_ROW_2:
        print("  Erro: o id informado não existe na outra tabela (FOREIGN KEY).")
    elif erro.errno == errorcode.ER_CHECK_CONSTRAINT_VIOLATED:
        print("  Erro: valor fora da regra permitida (CHECK).")
    else:
        print(f"  Erro do banco: {erro.msg}")
