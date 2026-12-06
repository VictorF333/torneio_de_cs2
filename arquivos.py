def carregar_jogadores(arquivo: str = "usuarios.txt") -> list:
    ar = open(arquivo, "r")
    linhas = ar.readlines()
    ar.close()
    lista = []

    for linha in linhas:
        linha = linha[:-1]
        jogador = tuple(linha.split(";"))
        lista.append(jogador)

    return lista

def carregar_esquipes(lista: list) -> dict:
    equipes = {}
    codigo = 100

    for jogador in lista:
        if jogador[2] not in equipes.values():
            equipes[f"{codigo}"] = jogador[2]
            codigo += 1

    return equipes

def validar_jogador(jogador: tuple) -> bool:
    if jogador[0] == "" or jogador[1] == "":
        print("Nenhum dado pode ficar vazio.")
        return False
    else:
        for a in carregar_jogadores():
            if jogador[0] in a:
                print("Esse jogador já foi adicionado.")
                return False
        print(">>> Jogador adcionado! <<<")
        return True

def cadastrar_jogador(jogador: tuple, arquivo: str = "usuarios.txt") -> None:
    codigo = 0
    for a in carregar_jogadores():
        if int(a[0]) >= codigo:
            codigo = int(a[0]) + 1

    ar = open(arquivo, "a")
    ar.write(f"{codigo};{jogador[0]};{jogador[1]}\n")
    ar.close()

def buscar_jogador(nome: str) -> bool:
    pass