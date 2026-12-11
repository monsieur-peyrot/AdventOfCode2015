import ast
fichier = open('input.txt','r')
msg = fichier.readlines()
dicos = []
for i in range(500):
    ligne = msg[i].split()
    chaine = "{" + '"'+ligne[2][0:len(ligne[2])-1]+'":' + ligne[3] + '"' + ligne[4][0:len(ligne[4])-1] + '":' + ligne[5] + '"' + ligne[6][0:len(ligne[6])-1] + '":' + ligne[7] + "}"
    dico = ast.literal_eval(chaine)
    dicos.append(dico)
dicoX =  {"children":3, "cats":7, "samoyeds":2, "pomeranians":3, "akitas":0, "vizslas":0, "goldfish":5, "trees":3, "cars":2, "perfumes":1}
dicogreater = ["cats", "trees"]
dicofewer = ["pomeranians", "goldfish"]
for i in range(500):
    dico = dicos[i]
    found = True
    for elt in dico:
        if elt in dicogreater:
            if dico[elt] < dicoX[elt]:
                found = False
        elif elt in dicofewer:
            if dico[elt] > dicoX[elt]:
                found = False
        else:
            if dico[elt] != dicoX[elt]:
                found = False
    if found:
        print("Sue", i + 1)