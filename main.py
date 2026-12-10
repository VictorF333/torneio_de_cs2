import arquivos as ar
import relatorios as rl

print(f"{"1° Torneio de CS2 do IFCN":^40}")

while True:
    listaJogadores = ar.carregar_jogadores()
    listaEquipes = ar.carregar_esquipes(listaJogadores)

    print(f"{" MENU ":=^40}")
    print(f"1 - Cadastrar Jogador")
    print(f"2 - Listar Jogadores")
    print(f"3 - Buscar Jogador")
    print(f"4 - Lançar Pontuação")
    print(f"5 - Listar Equipes")
    print(f"6 - Ver Pontuações ")
    print(f"7 - Relatórios")
    print(f"0 - Sair")

    try:
        escolha = int(input("Escolha: "))

        if escolha == 1:
            print(f"{" Cadastrar Jogadores ":=^40}")
            nome = input("Nome: ").strip().title()
            equipe = input("equipe: ").strip().title()
            jogador = (nome, equipe)

            if ar.validar_jogador(jogador):
                ar.cadastrar_jogador(jogador)
            
        elif escolha == 2:
            print(f"{" Listar Jogadores ":=^40}")
            if len(listaJogadores) == 0:
                print("Nenhum jogador foi cadastrado ainda.")
            else:
                print("Código     Nome            Equipe")
                print("----------------------------------")
                for a, b, c in listaJogadores:
                    print(f"{a:<10} {b:<15} {c}")

        elif escolha == 3:
            print(f"{" Burcar Jogador ":=^40}")
            nome = str(input("")).strip().lower()
            encontrado = False

            if nome == "":
                print("Um nome deve ser informado.")
            
            for jogador in listaJogadores:
                if nome in jogador[1].lower():
                    print("Dados sobre o jogador:")
                    print(f"Código: {jogador[0]}")
                    print(f"Nome: {jogador[1]}")
                    print(f"Equipe: {jogador[2]}")
                    encontrado = True

            if not encontrado:
                print("Jogador não encontrado")

        elif escolha == 4:
            print(f"{" Lançar Pontuação "}")

        elif escolha == 5:
            print(f"{" Listar Equipes "}")

        elif escolha == 6:
            print(f"{" Ver pontuação de uma equipe "}")

        elif escolha == 7:
            print(f"{"  "}")

        elif escolha == 0:
            print("Programa encerrado.")
            break

        else:
            print("Escolha somente uma das opções disponíveis.")

    except:
        print("Escolha somente números.")