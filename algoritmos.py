def fifo(requisicoes: list, memoria: list):
    # Contador de números de falta de informações em cada página. Page Faults.
    page_faults = 0
    # Ponteiro que delimita o momento exato na memória onde está sendo avaliado a entrada de valor.
    ponteiro = 0
    # Realizando uma cópia da lista de requisições para não alterar a original.
    requisicoes_copy = requisicoes.copy()

    """
    O algoritmo do FIFO se consiste em percorrer a lista de requisições e verificar se cada requisição já está presente na memória.
    Se a requisição não estiver presente, ela é adicionada na memória no índice do ponteiro, e o ponteiro é incrementado para o próximo índice.
    """

    while requisicoes_copy:
        requisicao = requisicoes_copy.pop(0)
        if requisicao not in memoria:
            memoria[ponteiro] = requisicao
            ponteiro = (ponteiro + 1) % len(memoria)
            page_faults += 1
    return page_faults
