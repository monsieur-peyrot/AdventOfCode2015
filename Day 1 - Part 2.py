fichier = open('input.txt', 'r', encoding="utf-8")
message = fichier.read()

# Version 1
floor = 0
character = 0
for elt in message:
    character += 1
    if elt == "(":
        floor += 1
    elif elt == ")":
        floor -=1
    if floor == -1:
        break
print(character)

# Version 2
floor = 0
character = 0
while floor != -1:
    elt = message[character]
    character += 1
    if elt == "(":
        floor += 1
    elif elt == ")":
        floor -=1
print(character)