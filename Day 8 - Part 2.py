fichier = open('input.txt','r')
prog = fichier.readlines()

nb_caracteres_encoded = 0
nb_caracteres_code = 0
nb_caracteres_memory = 0

for line in prog:
    line = line.strip()
    nb_caracteres_encoded += len(line) + 4 + line.count('"') + line.count("\\")
    nb_caracteres_code += len(line) + 2
    index = 0
    while index != len(line):
        if line[index] != "\\":
            nb_caracteres_memory += 1
        else:
            if line[index+1] == "\\":
                nb_caracteres_memory += 1
                index += 1
            elif line[index+1] == "x":
                nb_caracteres_memory += 1
                index += 3
            elif line[index+1] == '"':
                nb_caracteres_memory += 1
                index += 1
        index += 1
    
print(nb_caracteres_code - nb_caracteres_memory)
print(nb_caracteres_encoded - nb_caracteres_code)
