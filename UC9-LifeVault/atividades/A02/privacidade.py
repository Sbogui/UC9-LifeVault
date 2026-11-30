"""A02: verifica se uma planilha recebida traz dados além da finalidade."""
import csv
import re
import sys

NECESSARIOS = {"codigo", "descricao", "quantidade"}
EMAIL = r'[^@\s]+@[^@\s]+\.[^@\s]+'
CPF = r'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b'
# Critério novo (CA-P06): telefone brasileiro, ex.: (00) 90000-0000 ou 00 90000-0000.
TELEFONE = r'\(?\b\d{2}\)?\s?9?\d{4}-\d{4}\b'


def campos_sem_finalidade(cabecalho, necessarios):
    """Devolve, na ordem do cabeçalho, as colunas que não estão em necessarios.
    A comparação ignora espaços nas pontas e diferença entre maiúsculas e minúsculas."""
    normalizados = {nome.strip().casefold() for nome in necessarios}
    return [coluna for coluna in cabecalho if coluna.strip().casefold() not in normalizados]


def parece_dado_pessoal(valor):
    """True se o texto contém algo com formato de e-mail, CPF (000.000.000-00) ou telefone."""
    return any(re.search(padrao, valor) for padrao in (EMAIL, CPF, TELEFONE))


if __name__ == "__main__":
    with open(sys.argv[1], newline="", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        cabecalho = next(leitor)
        linhas = list(leitor)
    colunas = campos_sem_finalidade(cabecalho, NECESSARIOS)
    marcadas = [n for n, linha in enumerate(linhas, 1) if any(parece_dado_pessoal(v) for v in linha)]
    print("Colunas sem finalidade:", "PENDENTE" if colunas is None else colunas)
    print("Linhas com dado pessoal:", marcadas)
