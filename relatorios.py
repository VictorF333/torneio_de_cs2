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

