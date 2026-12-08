
from datetime import date


def formatar(valor):
    if valor is None:
        return "-"
    if isinstance(valor, date):
        return valor.strftime("%d/%m/%Y")
    return str(valor)


def mostrar_tabela(cabecalhos, linhas):
    if not linhas:
        print("  Nenhum registro encontrado.")
        return
    linhas = [[formatar(v) for v in linha] for linha in linhas]
    larguras = [max(len(str(c)), *(len(l[i]) for l in linhas)) for i, c in enumerate(cabecalhos)]
    separador = "  +" + "+".join("-" * (w + 2) for w in larguras) + "+"
    print(separador)
    print("  | " + " | ".join(c.ljust(w) for c, w in zip(cabecalhos, larguras)) + " |")
    print(separador)
    for linha in linhas:
        print("  | " + " | ".join(v.ljust(w) for v, w in zip(linha, larguras)) + " |")
    print(separador)


def menu(titulo, opcoes):
    print(f"\n===== {titulo} =====")
    for numero, texto in opcoes:
        print(f"  {numero} - {texto}")
    validas = [numero for numero, _ in opcoes]
    while True:
        escolha = input("Escolha: ").strip()
        if escolha in validas:
            return escolha
        print(f"  Opção inválida. Digite um destes números: {', '.join(validas)}")
