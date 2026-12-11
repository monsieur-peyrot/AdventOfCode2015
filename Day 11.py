input = "hepxcrrq"		# First Part
input = "hepxxyzz"		# Second Part

def suivant(chaine):
    temp = list(chaine)
    index = 7
    fini = False
    while not fini:
        car = ord(chaine[index])
        if car == 122:
            temp[index] = "a"
            index -= 1
            if index <0:
                fini = True
        else:
            temp[index] = chr(car + 1)
            fini = True
    resultat = ""
    for elt in temp:
        resultat += elt
    return resultat

def est_valide(chaine):
    interdit = "iol"
    for lettre in interdit:
        if lettre in chaine:
            return False
    suite = []
    for i in range(97, 121):
        suite.append(chr(i) + chr(i+1) + chr(i+2))
    trouve = False
    for elt in suite:
        if elt in chaine:
            trouve = True
    if not trouve:
        return False
    double = []
    for i in range(97,123):
        double.append(chr(i) + chr(i))
    nombre = 0
    for elt in double:
        if chaine.count(elt) == 1:
            nombre += 1
    if nombre < 2:
        return False
    return True

valide = False
while not valide:
    input = suivant(input)
    if est_valide(input):
        valide = True
    #print(input, valide)
print(input)
