#a função open pertence à biblioeca padrão do python.
'''
open(nome_arquivo, modo)       #caso o arquivo não esteja na mesma pagina do .py, coloque o nome como o endereço completo. C://documents/etc
'''

#modo r(ler arquivo); w(escrever, apaga conteúdo anterior); a(adicionar conteúdo); x(criar arquivo). #o python cria o arquivo automaticamente com w ou a

arquivo = open("dados.txt", "w")

arquivo.write("Olá Mundo")

arquivo.close()

arquivo = open("dados.txt", "r")

conteudo = arquivo.read()


