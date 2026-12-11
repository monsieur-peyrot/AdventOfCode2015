fichier = open('input.txt','r')
msg = fichier.readlines()
contenants = []
for elt in msg:
    contenants.append(int(elt[0:len(elt)-1]))
nbits = len(contenants)
nombre = 2 ** nbits
good = []
for i in range(nombre):
    chaine = bin(i)[2:]
    while len(chaine) < nbits:
        chaine = "0" + chaine
    combinaison = []
    somme = 0
    for j in range(nbits):
        if chaine[j] == "1":
            combinaison.append(contenants[j])
            somme += contenants[j]
    if somme == 150:
        good.append(combinaison)
        print(combinaison)
print()
print("Il y a", len(good), "combinaisons")

# Part two

nb_min = 20
for i in range(len(good)):
    if len(good[i]) < nb_min:
        nb_min = len(good[i])
nombre_2 = 0
for i in range(len(good)):
    if len(good[i]) == nb_min:
        nombre_2 += 1
print()
print("Il y a", nombre_2, "combinaisons avec seulement", nb_min, "contenants")