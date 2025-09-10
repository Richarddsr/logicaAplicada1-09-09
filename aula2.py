#aula revisão
alunos = []
notas = []
while True:
    print("Digite 'sair' para encerrar")
    nome = (input("Digite o nome do aluno: "))
    if nome.lower() == "sair":
        break
    alunos.append(nome)

    nota = input("Digite a nota do aluno: ")
    if nota.lower() == "sair":
        break
    notas.append((float(nota)))

if notas:
    media = sum(notas) / len(notas)
    print("Alunos:", alunos)
    print("Notas:", notas)
    print("Media:", media)
else:
    print("Nenhuma nota foi inserida.")

if media >= 7:
    print("A turma tem uma media de", media, )
else:
    print("A turma tem uma media de", media, )


    

    
