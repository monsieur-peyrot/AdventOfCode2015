fichier = open('input.txt', 'r', encoding="utf-8")
message = fichier.read()

houses = [[0, 0]]
x_santa = 0
y_santa = 0
x_robot = 0
y_robot = 0

N = len(message)

for i in range(0, N, 2):
    # Mouvement Santa
    command = message[i]
    if command == "^":
        y_santa += 1
    elif command == "v":
        y_santa -= 1
    elif command == "<":
        x_santa -= 1
    elif command == ">":
        x_santa += 1
    if [x_santa, y_santa] not in houses:
        houses.append([x_santa, y_santa])
    # Mouvement Robot
    command = message[i + 1]
    if command == "^":
        y_robot += 1
    elif command == "v":
        y_robot -= 1
    elif command == "<":
        x_robot -= 1
    elif command == ">":
        x_robot += 1
    if [x_robot, y_robot] not in houses:
        houses.append([x_robot, y_robot])

print(len(houses))
