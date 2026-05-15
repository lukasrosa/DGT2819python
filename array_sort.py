# Microatividade 1 - Ordenação de arrays com Python

numeros = [42, 7, 93, 15, 68, 3, 77, 29, 54, 11, 88, 36, 61, 24, 50]

print("Array original:")
print(numeros)

numeros.sort()
print("\nArray ordenado de forma crescente:")
print(numeros)

numeros.sort(key=None, reverse=True)
print("\nArray ordenado de forma decrescente:")
print(numeros)

# Array de strings com dados pessoais
pessoas = [
    "Carlos Silva",
    "Ana Souza",
    "Roberto Lima",
    "Beatriz Santos",
    "Marcos Oliveira",
    "Juliana Costa",
    "Fernando Pereira",
    "Larissa Alves"
]

print("\n--- Array de strings ---")
print("Array original:")
print(pessoas)

pessoas.sort()
print("\nArray ordenado de forma crescente:")
print(pessoas)

pessoas.sort(key=None, reverse=True)
print("\nArray ordenado de forma decrescente:")
print(pessoas)
