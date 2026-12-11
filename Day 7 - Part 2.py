# Lecture du fichier input
fichier = open('input.txt', 'r', encoding="utf-8")
message = fichier.readlines()

# Liste des variables
variables = {}

# Exécution du programme
for line in message:
    line = line.strip().split()
    if len(line) == 5:
        # Traitement des instructions à deux paramètres
        var1 = line[0]
        if var1[0] >= "0" and var1[0] <= "9":
            # Constante numérique
            var1 = int(var1)
        var2 = line[2]
        if var2[0] >= "0" and var2[0] <= "9":
            # Constante numérique
            var2 = int(var2)
        var3 = line[4]
        operation = line[1]
        variables[var3] = [var1, operation, var2]
    elif len(line) == 4:
        # Traitement de l'instruction à un seul paramètre (NOT)
        var1 = line[1]
        if var1[0] >= "0" and var1[0] <= "9":
            # Constante numérique
            var1 = int(var1)
        var2 = line[3]
        variables[var2] = ["NOT", var1]
    else:
        # Traitement de l'affectation de variable
        var1 = line[0]
        if var1[0] >= "0" and var1[0] <= "9":
            # Constante numérique
            var1 = int(var1)
        var2 = line[2]
        variables[var2] = var1
variables["b"] = 46065

# Fonction "calculer"
def calculer(variables, signal):
    if isinstance(signal, int):
        return signal
    instruction = variables[signal]
    #print(signal, instruction)
    if isinstance(instruction, int):
        return instruction
    elif isinstance(instruction, str):
        resultat = calculer(variables, instruction)
    elif instruction[0] == "NOT":
        resultat = ~calculer(variables, instruction[1]) & 65535
    elif instruction[1] == "AND":
        resultat = calculer(variables, instruction[0]) & calculer(variables, instruction[2])
    elif instruction[1] == "OR":
        resultat = calculer(variables, instruction[0]) | calculer(variables, instruction[2])
    elif instruction[1] == "LSHIFT":
        resultat = calculer(variables, instruction[0]) << calculer(variables, instruction[2])
    elif instruction[1] == "RSHIFT":
        resultat = calculer(variables, instruction[0]) >> calculer(variables, instruction[2])
    variables[signal] = resultat
    return resultat
    
print(calculer(variables, "a"))
