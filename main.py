lista_nomes = []
lista_medias = []

while True:
    print("\n--- MENU ---")
    print("1. Cadastrar novo aluno")
    print("2. Mostrar lista de alunos")
    print("3. Remover um aluno")
    print("4. Mostrar relatório final")
    print("5. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome do aluno: ")
        
        if nome in lista_nomes:
            print("Esse aluno já está cadastrado!")
        else:
            soma_notas = 0
            
            for i in range(1, 4):
                while True:
                    nota = float(input(f"Digite a nota {i} (0 a 10): "))
                    if nota >= 0 and nota <= 10:
                        soma_notas = soma_notas + nota
                        break
                    print("Nota inválida! Digite novamente.")
            
            
            media = soma_notas / 3
            
            
            lista_nomes.append(nome)
            lista_medias.append(media)
            print("Aluno cadastrado com sucesso!")

    elif opcao == "2":
        if len(lista_nomes) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            
            for i in range(len(lista_nomes)):
                if lista_medias[i] >= 6:
                    situacao = "Aprovado"
                else:
                    situacao = "Reprovado"
                print(f"Aluno: {lista_nomes[i]} | Média: {lista_medias[i]} | Situação: {situacao}")

    elif opcao == "3":
        nome_remover = input("Digite o nome do aluno que quer remover: ")
        
        if nome_remover in lista_nomes:
            
            for i in range(len(lista_nomes)):
                if lista_nomes[i] == nome_remover:
                    posicao = i
            
            
            lista_nomes.pop(posicao)
            lista_medias.pop(posicao)
            print("Aluno removido!")
        else:
            print("Aluno não encontrado.")

    elif opcao == "4":
        if len(lista_nomes) == 0:
            print("Nenhum aluno cadastrado para gerar relatório.")
        else:
            
            aprovados = 0
            reprovados = 0
            soma_tudo = 0
            
            maior_media = lista_medias[0]
            aluno_maior = lista_nomes[0]
            menor_media = lista_medias[0]
            aluno_menor = lista_nomes[0]

            for i in range(len(lista_nomes)):
                soma_tudo = soma_tudo + lista_medias[i]
                
               
                if lista_medias[i] >= 6:
                    aprovados = aprovados + 1
                else:
                    reprovados = reprovados + 1
                
                
                if lista_medias[i] > maior_media:
                    maior_media = lista_medias[i]
                    aluno_maior = lista_nomes[i]
                
                
                if lista_medias[i] < menor_media:
                    menor_media = lista_medias[i]
                    aluno_menor = lista_nomes[i]

            print(f"Total de alunos: {len(lista_nomes)}")
            print(f"Aprovados: {aprovados} | Reprovados: {reprovados}")
            print(f"Média geral da turma: {soma_tudo / len(lista_nomes)}")
            print(f"Maior média: {aluno_maior} ({maior_media})")
            print(f"Menor média: {aluno_menor} ({menor_media})")

    elif opcao == "5":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida!")