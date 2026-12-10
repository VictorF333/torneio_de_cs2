from datetime import datetime

def ranking(lista: list) -> list:
    ranking = []
    for a,b,c in lista:
        ranking.append((c,a))

    ranking.sort(reverse=True)
    return ranking

def eficiencia(lista: list) -> list:
    efici  = []
    for a in lista:
        if not a[1] == 0:
            pontosPorRodadas = a[2]/a[1]
            efici.append((pontosPorRodadas,a[0]))

    efici.sort(reverse=True)
    return efici

def media_dos_pontos(lista:list) -> float:
    soma = 0
    for dados in lista:
        soma += dados[2]
    media = soma/len(lista)
    return media

def salvar_relatorio(lista1: list, lista2: list, lista3:list, arquivo: str = "relatorio.txt") -> None:
    agora = datetime.now()
    ar = open(arquivo, "w")
    ar.write(f"Relatorio - {agora.strftime("%d/%m/%Y %H:%M")}\n")
    ar.write("Ranking dos 3 primeiros colocados:\n")
    for a in range(3):
        ar.write(f"{a+1} Lugar - equipe {lista1[a][1]} ({lista1[a][0]} pontos)\n")
    ar.write("Equipes com melhor eficiencia (mais pontos por rodada):\n")
    for a in range(3):
        ar.write(f"{a+1} - equipe {lista2[a][1]} ({lista2[a][0]} pontos p/ rodada)\n")
    ar.write(f"Media dos pontos: {media_dos_pontos(lista3):.2f}\n")
    ar.close()
