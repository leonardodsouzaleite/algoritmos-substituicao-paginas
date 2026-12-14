def fifo(entrada: list) -> int:
    # Retorna 0 caso a lista de entrada esteja vazia.
    if not entrada:
        return 0

    # O primeiro valor da lista define a quantidade de quadros (tamanho) da memória.
    tamanho_memoria = entrada[0]
    # Os valores restantes representam a sequência de requisições de páginas.
    requisicoes = entrada[1:]

    # Garante que o tamanho da memória seja válido para evitar divisão por zero ou memória vazia.
    if tamanho_memoria <= 0:
        raise ValueError("O tamanho da memória deve ser maior que zero.")

    # Contador de números de falta de informações em cada página. Page Faults.
    page_faults = 0
    # Ponteiro que delimita o momento exato na memória onde está sendo avaliado a entrada de valor.
    ponteiro = 0
    # Inicializa a memória vazia com a capacidade definida pelo primeiro valor.
    memoria = [None] * tamanho_memoria

    """
    O algoritmo do FIFO se consiste em percorrer a lista de requisições e verificar se cada requisição já está presente na memória.
    Se a requisição não estiver presente, ela é adicionada na memória no índice do ponteiro, e o ponteiro é incrementado para o próximo índice.
    """
    for requisicao in requisicoes:
        if requisicao not in memoria:
            memoria[ponteiro] = requisicao
            ponteiro = (ponteiro + 1) % tamanho_memoria
            page_faults += 1

    return page_faults

def lru(entrada: list) -> int:
    # Retorna 0 caso a lista de entrada esteja vazia.
    if not entrada:
        return 0

    # O primeiro valor define a quantidade de quadros (capacidade da RAM).
    tamanho_memoria = entrada[0]
    # Os demais valores são a sequência de requisições de páginas.
    requisicoes = entrada[1:]

    if tamanho_memoria <= 0:
        raise ValueError("O tamanho da memória deve ser maior que zero.")

    page_faults = 0

    # Dicionário nativo ordenado por ordem de inserção/acesso:
    # - Primeira chave: menos recentemente usada (vítima)
    # - Última chave: mais recentemente usada
    memoria = {}

    for requisicao in requisicoes:
        # CASO 1: HIT 
        if requisicao in memoria:
            # Remove a chave da posição antiga e insere de volta no final
            del memoria[requisicao]
            memoria[requisicao] = None

        # CASO 2: MISS
        else:
            page_faults += 1

            # Se a memória estiver cheia, remove a primeira chave do dicionário
            if len(memoria) == tamanho_memoria:
                vitima = next(iter(memoria))
                del memoria[vitima]

            # Insere a nova página no final do dicionário
            memoria[requisicao] = None

    return page_faults 

def otm(entrada: list) -> int:
    if not entrada:
        return 0

    tamanho_memoria = entrada[0]
    requisicoes = entrada[1:]

    if tamanho_memoria <= 0:
        raise ValueError("O tamanho da memória deve ser maior que zero.")

    page_faults = 0
    memoria = []

    for indice, requisicao in enumerate(requisicoes):
        if requisicao in memoria:
            continue

        page_faults += 1

        if len(memoria) < tamanho_memoria:
            memoria.append(requisicao)
        else:
            futuras = requisicoes[indice + 1:]
            distancia_vitima = -1
            vitima = memoria[0]

            for pagina in memoria:
                if pagina not in futuras:
                    vitima = pagina
                    break

                distancia = futuras.index(pagina)
                if distancia > distancia_vitima:
                    distancia_vitima = distancia
                    vitima = pagina

            memoria[memoria.index(vitima)] = requisicao

    return page_faults
