fichier = open('input.txt','r')
msg = fichier.readlines()

N = 100
line = ["."] * N
grid = []
for i in range(N):
    grid.append(list(line))
for y in range(N):
    line = msg[y]
    for x in range(N):
        car = line[x]
        grid[y][x] = car

"""N = 6
grid = []
lines = [".#.#.#","...##.","#....#","..#...","#.#..#","####.."]
for y in range(N):
    lig = []
    for x in range(N):
        lig.append(lines[y][x])
    grid.append(lig)"""
        
def voisins(grid, x, y):
    N = len(grid)
    somme = 0
    for xx in range(x - 1, x + 2):
        for yy in range(y - 1, y + 2):
            if (xx >= 0 and xx < N) and (yy >= 0 and yy < N):
                if grid[yy][xx] == "#":
                    somme += 1
    if grid[y][x] == "#":
        somme -=1
    return somme

def suivant(grid):
    N = len(grid)
    line = ["."] * N
    newgrid = []
    for i in range(N):
        newgrid.append(list(line))
    for x in range(N):
        for y in range(N):
            nb = voisins(grid, x, y)
            if grid[y][x] == "#":
                if nb > 1 and nb < 4:
                    newgrid[y][x] = "#"
                else:
                    newgrid[y][x] = "."
            else:
                if nb == 3:
                    newgrid[y][x] = "#"
                else:
                    newgrid[y][x] = "."
    return newgrid

def affiche(grid):
    N = len(grid)
    print()
    for y in range(N):
        chaine = ""
        for x in range(N):
            chaine += grid[y][x]
        print(chaine)
    print()
    return None

def compte(grid):
    N = len(grid)
    somme = 0
    for y in range(N):
        for x in range(N):
            if grid[y][x] == "#":
                somme += 1
    return somme

def corner(grid):
    N = len(grid)
    grid[0][0] = "#"
    grid[0][N-1] = "#"
    grid[N-1][0] = "#"
    grid[N-1][N-1] = "#"
    return None

for i in range(1, 101):
    print("Etape numéro", i)
    grid = suivant(grid)
    corner(grid)
print()
print(compte(grid))