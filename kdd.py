# Trabalho Prático - KDD: Glossário de palavras ordenadas
# Leitura de arquivo txt, separação por palavras e comparação de algoritmos de ordenação

import time
import copy


def bubble_sort(array):
    arr = copy.copy(array)
    for i in range(len(arr)):
        for j in range(0, len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp
    return arr


def selection_sort(array):
    arr = copy.copy(array)
    for i in range(len(arr)):
        menor = i
        for j in range(i + 1, len(arr)):
            if arr[menor] > arr[j]:
                menor = j
        arr[i], arr[menor] = arr[menor], arr[i]
    return arr


palavras = list()

with open("loremipsum.txt", "r") as arquivo:
    for linha in arquivo:
        for palavra in linha.split():
            palavra_limpa = palavra.strip(".,;:!?\"'()[]").lower()
            if palavra_limpa:
                palavras.append(palavra_limpa)

print(f"Total de palavras lidas: {len(palavras)}")
print("Primeiras 10 palavras:", palavras[:10])
print()

# Bubble Sort
inicio = time.time()
resultado_bubble = bubble_sort(palavras)
fim = time.time()
tempo_bubble = fim - inicio
print(f"Bubble Sort - tempo: {tempo_bubble:.6f} segundos")
print("Primeiras 10 palavras ordenadas:", resultado_bubble[:10])
print()

# Selection Sort
inicio = time.time()
resultado_selection = selection_sort(palavras)
fim = time.time()
tempo_selection = fim - inicio
print(f"Selection Sort - tempo: {tempo_selection:.6f} segundos")
print("Primeiras 10 palavras ordenadas:", resultado_selection[:10])
print()

# Método nativo sort
lista_nativa = copy.copy(palavras)
inicio = time.time()
lista_nativa.sort()
fim = time.time()
tempo_sort = fim - inicio
print(f"Método sort nativo - tempo: {tempo_sort:.6f} segundos")
print("Primeiras 10 palavras ordenadas:", lista_nativa[:10])
print()

# Comparativo
print("=" * 45)
print("Comparativo de performance:")
print(f"  Bubble Sort:    {tempo_bubble:.6f}s")
print(f"  Selection Sort: {tempo_selection:.6f}s")
print(f"  Sort nativo:    {tempo_sort:.6f}s")
print("=" * 45)

# Método escolhido: sort nativo (melhor performance)
# Salvando as palavras ordenadas em novo arquivo
with open("palavras_ordenadas.txt", "w") as saida:
    for palavra in lista_nativa:
        saida.write(palavra + "\n")

print("\nArquivo 'palavras_ordenadas.txt' gerado com sucesso!")
