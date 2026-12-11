fichier = open('input.txt', 'r', encoding="utf-8")
message = fichier.read()

houses = [[0, 0]]
x = 0
y = 0

for command in message:
    if command == "^":
        y += 1
    elif command == "v":
        y -= 1
    elif command == "<":
        x -= 1
    elif command == ">":
        x += 1
    if [x, y] not in houses:
        houses.append([x, y])

print(len(houses))
