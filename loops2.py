#aula sobre loops2

# declarações
alunos = []
notas = []
media = 6.0
minimo = 3.0

# entradas e processamento
for i in range(5):
    aluno = input("Digite o nome do aluno: ")
    nota = float(input("Digite a nota do aluno: "))
    alunos.append(aluno)
    notas.append(nota)

    if nota >= media:
        print(f"O aluno {aluno} está aprovado com a média {media}.")
    elif nota >= minimo:
        print(f"O aluno {aluno} está de recuperação.")
    else:
        print(f"O aluno {aluno} está reprovado.")