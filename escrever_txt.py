# Microatividade 5 - Escrita de dados em arquivo externo

arquivo = open("texto.txt", "w")

texto = list()
texto.append("Persistência de dados é fundamental em qualquer sistema.\n")
texto.append("Python oferece recursos simples para leitura e escrita de arquivos.\n")
texto.append("O método open permite abrir arquivos em diferentes modos.\n")
texto.append("O modo 'w' cria um novo arquivo ou sobrescreve um existente.\n")
texto.append("O modo 'r' abre um arquivo existente somente para leitura.\n")

arquivo.writelines(texto)
arquivo.close()

print("Arquivo 'texto.txt' criado com sucesso!")
print("\nConteúdo gravado:")
for linha in texto:
    print(linha, end="")
