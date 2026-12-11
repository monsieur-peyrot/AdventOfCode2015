# Lecture du fichier input
fichier = open('input.txt', 'r', encoding="utf-8")
message = fichier.readlines()

# Fabrication de la grille
grid = []
line = [0] * 1000
for i in range(1000):
    grid.append(list(line))
    
# Nombre de lampes allumées
lights = 0
    
# Exécution des commandes
for line in message:
    line = line.split()
    # turn on & turn off
    if line[0] == "turn":
        x1 = int(line[2].split(",")[0])
        y1 = int(line[2].split(",")[1])
        x2 = int(line[4].split(",")[0])
        y2 = int(line[4].split(",")[1])
        xa, xb = min(x1, x2), max(x1, x2)
        ya, yb = min(y1, y2), max(y1, y2)
        for x in range(xa, xb + 1):
            for y in range(ya, yb + 1):
                if line[1] == "on":
                    if grid[y][x] != 1:
                        grid[y][x] = 1
                        lights += 1
                else:
                    if grid[y][x] != 0:
                        grid[y][x] = 0
                        lights -= 1
    # toggle
    else:
        x1 = int(line[1].split(",")[0])
        y1 = int(line[1].split(",")[1])
        x2 = int(line[3].split(",")[0])
        y2 = int(line[3].split(",")[1])
        xa, xb = min(x1, x2), max(x1, x2)
        ya, yb = min(y1, y2), max(y1, y2)
        for x in range(xa, xb + 1):
            for y in range(ya, yb + 1):
                if grid[y][x] == 0:
                    grid[y][x] = 1
                    lights += 1
                else:
                    grid[y][x] = 0
                    lights -= 1

print(lights)