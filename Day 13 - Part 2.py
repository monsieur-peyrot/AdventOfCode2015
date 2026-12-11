import itertools

fichier = open('input.txt','r')
msg = fichier.readlines()
tableau = []
for ligne in msg:
    donnees = []
    ligne = ligne.split()
    donnees.append(ligne[0])
    donnees.append(ligne[10][0:len(ligne[10])-1])
    if ligne[2] == "gain":
        donnees.append(int(ligne[3]))
    else:
        donnees.append(-int(ligne[3]))
    tableau.append(donnees)
convives = []
for ligne in tableau:
    if ligne[0] not in convives:
        convives.append(ligne[0])
for i in range(len(convives)):
    donnees = []
    donnees.append(convives[i])
    donnees.append("Moi")
    donnees.append(0)
    donnees = []
    donnees.append("Moi")
    donnees.append(convives[i])
    donnees.append(0)
convives.append("Moi")
permutations = list(itertools.permutations(convives))
best = 0
for ligne in permutations:
    happiness = 0
    ligne = list(ligne)
    ligne.append(ligne[0])
    for i in range(len(ligne)-1):
        first = ligne[i]
        second = ligne[i+1]
        for j in range(len(tableau)):
            if first == tableau[j][0] and second == tableau[j][1]:
                happiness += tableau[j][2]
            if second == tableau[j][0] and first == tableau[j][1]:
                happiness += tableau[j][2]
    if happiness > best:
        best = happiness
print(best)
                