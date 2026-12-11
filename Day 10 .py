input = "1321131112"

def traitement(chaine):
    liste = []
    index_start = 0
    index_end = 0
    fini = False
    car = chaine[index_start]
    while not fini:
        index_end += 1
        if index_end < len(chaine):
            if chaine[index_end] == car[0]:
                car += chaine[index_end]
            else:
                liste.append(car)
                index_start = index_end
                car = chaine[index_start]
        else:
            fini = True
    liste.append(car)
    resultat = ""
    for elt in liste:
        resultat += str(len(elt)) + elt[0]
    return resultat

for i in range(1, 51):
    input = traitement(input)
    if i == 40 or i == 50:
        print(i, len(input))