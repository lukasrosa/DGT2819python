# Microatividade 2 - Algoritmo Bubble Sort

def bubbleSort(array):
    for i in range(len(array)):
        for j in range(0, len(array) - i - 1):
            if array[j] > array[j + 1]:
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp

numeros = [73, 8, 45, 91, 27, 56, 12, 84, 39, 67, 3, 78, 21, 95, 34]

print("Array antes da ordenação:")
print(numeros)

bubbleSort(numeros)

print("\nArray ordenado com Bubble Sort:")
print(numeros)
