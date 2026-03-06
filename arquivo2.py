arquivo = open("dados.txt", "w")

arquivo.write(input('Digite algo: '))

arquivo.close()

arquivo = open("dados.txt", "r")

escreva = arquivo.read()

print(escreva)

arquivo.close()
