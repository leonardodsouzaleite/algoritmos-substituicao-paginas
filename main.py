from algoritmos import fifo


if __name__ == "__main__":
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

    fifo_page_faults = fifo(requisicoes)

    print(f"FIFO: {fifo_page_faults}")
