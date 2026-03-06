with open("dados.txt", "w") as arquivo:               #o 'with' fecha o arquivo automaticamente, e o 'as' dá um nome para ele
    arquivo.write("Python é incrível")

with open("dados.txt", "r") as arquivo:
    texto = arquivo.read()
    print(texto)

with open("nomes.txt", "w") as arquivo:
    arquivo.write("Ana\n")
    arquivo.write('Carlos\n')
    arquivo.write('Maria\n')

with open("nomes.txt", "r") as arquivo:
    for linha in arquivo:
        print(linha.strip())