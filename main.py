#GRUPO: PEDRO FRANÇA NUNES MOREIRA E LEONARDO SOUZA LEITE
import os
import sys
from algoritmos import fifo, lru, otm


# ==LEITURA DA ENTRADA==#
# Lê o arquivo e retorna uma lista de linhas do arquivo
def ler_entrada() -> list[str]:
    # Argumento via terminal: python3 main.py arquivo.txt
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r", encoding="utf-8") as arquivo:
            return arquivo.read().splitlines()

    # Redirecionamento via stdin: python3 main.py < arquivo.txt
    if not sys.stdin.isatty():
        conteudo = sys.stdin.read()
        if conteudo.strip():
            return conteudo.splitlines()

    # Fallback para arquivo local padrão: python3 main.py
    if os.path.exists("entrada.txt"):
        with open("entrada.txt", "r", encoding="utf-8") as arquivo:
            return arquivo.read().splitlines()

    raise FileNotFoundError("Nenhum arquivo de entrada foi informado ou encontrado.")


# ==TRATAMENTO DA ENTRADA==#
def tratar_entrada(linhas: list[str]) -> list[int]:
    entrada_tratada = []

    for linha in linhas:
        if linha.strip():  # Ignora linhas em branco
            for valor in linha.split():
                entrada_tratada.append(int(valor))

    # O resultado final é uma lista simples de inteiros:
    # índice 0 = quantidade de quadros na RAM
    # índices 1..n = sequência de referências às páginas
    return entrada_tratada


if __name__ == "__main__":
    linhas = ler_entrada()
    requisicoes = tratar_entrada(linhas)

    fifo_page_faults = fifo(requisicoes)
    otm_page_faults = otm(requisicoes)
    lru_page_faults = lru(requisicoes)

    print(f"FIFO {fifo_page_faults}")
    print(f"OTM {otm_page_faults}")
    print(f"LRU {lru_page_faults}")
