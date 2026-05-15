# Microatividade 4 - Leitura de dados a partir de arquivo externo

arquivo = open("loremipsum.txt", "r")
conteudo = arquivo.read()
arquivo.close()

print("Conteúdo completo do arquivo:")
print(conteudo)

arquivo = open("loremipsum.txt", "r")
primeira_linha = arquivo.readline()
arquivo.close()

print("Primeira linha do arquivo:")
print(primeira_linha)

arquivo = open("loremipsum.txt", "r")
tres_primeiros = arquivo.read(3)
arquivo.close()

print("Três primeiros caracteres do arquivo:")
print(tres_primeiros)

print("\nLeitura usando instrução 'with':")
with open("loremipsum.txt", "r") as arquivo:
    conteudo = arquivo.read()
    print(conteudo)
