
import os

from dotenv import load_dotenv

load_dotenv()

HOST = os.getenv("HOST_BANCO", "localhost")
USUARIO_BANCO = os.getenv("USUARIO_BANCO", "root")
SENHA_BANCO = os.getenv("SENHA_BANCO", "")
NOME_BANCO = os.getenv("NOME_BANCO", "biblioteca")
