fichier = open('input.txt', 'r', encoding="utf-8")
message = fichier.read()

floor = 0

for elt in message:
    if elt == "(":
        floor += 1
    elif elt == ")":
        floor -=1
       
print(floor)