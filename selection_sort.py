# Microatividade 3 - Algoritmo Selection Sort

array = [62, 17, 83, 44, 9, 71, 28, 55, 96, 33, 48, 6, 87, 22, 69]

print("Array antes da ordenação:")
print(array)

for i in range(len(array)):
    menor = i
    for j in range(i + 1, len(array)):
        if array[menor] > array[j]:
            menor = j
    array[i], array[menor] = array[menor], array[i]

print("\nArray ordenado com Selection Sort:")
print(array)
