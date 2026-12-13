# algoritmos-substituicao-paginas
Trabalho da disciplina de Sistemas Operacionais. Implementação de algoritmos de substituição de páginas, especificamente:
     - FIFO: First-In, First-Out
     - OTM: Ótimo
     - LRU: (Least Recently Used ou Menos Recentemente Utilizado)

O programa suporta três formas de leitura do arquivo de processos, na seguinte ordem de prioridade:

    1.Argumento via linha de comando:passando o caminho do arquivo diretamente na execução. python3 main.py caminho/para/arquivo.txt

    2.Redirecionamento da entrada padrão (stdin): enviando o conteúdo do arquivo pelo fluxo padrão do terminal. python3 main.py < caminho/para/arquivo.txt

    3.Arquivo padrão no diretório: executando o script sem argumentos, caso exista um arquivo chamado entrada.txt na mesma pasta do main.py. python3 main.py
