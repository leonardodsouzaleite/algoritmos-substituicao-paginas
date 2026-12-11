from algoritmos import fifo


if __name__ == "__main__":
    ram_tam = 10
    requisicoes = []
    pagina = 0

    while True:
        entrada = input().strip()

        if entrada == "":
            break

        try:
            numero = int(entrada)
            requisicoes.append(numero)
        except ValueError:
            print("Valor inválido! Por favor, digite apenas números inteiros.")

    print("Requisições registradas:", requisicoes)

    fifo_page_faults = fifo(requisicoes, [None] * ram_tam)

    print(f"FIFO - Número de page faults: {fifo_page_faults}")
