import csv          #para tabelas, obrigatório importar bibilioteca csv

with open('alunos.csv', 'w', newline='') as arquivo:  #newline='', significa que a primeira linha está em branco
    escritor = csv.writer(arquivo)

    escritor.writerow(['Nome', 'Nota'])
    escritor.writerow(['Ana', 8])
    escritor.writerow(['Carlos', 7])

with open('alunos.csv', 'r') as arquivo:
    leitor = csv.reader(arquivo)

    for linha in leitor:
        print(linha)