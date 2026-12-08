
from datetime import date, datetime


def ler_texto(pergunta, atual=None, obrigatorio=True):
    if atual is not None:
        pergunta = f"{pergunta} [{atual}]"
    while True:
        valor = input(f"  {pergunta}: ").strip()
        if valor:
            return valor
        if atual is not None:
            return atual
        if not obrigatorio:
            return None
        print("  Campo obrigatório.")


def ler_inteiro(pergunta, atual=None, obrigatorio=True):
    while True:
        valor = ler_texto(pergunta, atual, obrigatorio)
        if valor is None:
            return None
        try:
            return int(valor)
        except ValueError:
            print("  Digite um número inteiro.")


def ler_data(pergunta, atual=None):
    if isinstance(atual, date):
        atual = atual.strftime("%d/%m/%Y")
    while True:
        valor = ler_texto(f"{pergunta} (dd/mm/aaaa)", atual)
        try:
            return datetime.strptime(valor, "%d/%m/%Y").date()
        except ValueError:
            print("  Data inválida. Use dd/mm/aaaa.")


def confirmar(pergunta):
    return input(f"  {pergunta} (s/n): ").strip().lower() == "s"
