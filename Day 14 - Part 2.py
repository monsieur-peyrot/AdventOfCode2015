fichier = open('input.txt','r')
msg = fichier.readlines()
nb = len(msg)
nom = []
vitesse = []
temps = []
repos = []
for elt in msg:
    elt = elt.split()
    nom.append(elt[0])
    vitesse.append(int(elt[3]))
    temps.append(int(elt[6]))
    repos.append(int(elt[13]))
chronologie = []
distance = [0] * nb
for i in range(nb):
    chronologie.append([1] * temps[i] + [0] * repos[i])
duree = 2503
points = [0] * nb
for seconde in range(duree):
    for i in range(nb):
        if chronologie[i][seconde % len(chronologie[i])] == 1:
            distance[i] += vitesse[i]
    maximum = 0
    for i in range(nb):
        if distance[i] > maximum:
            maximum = distance[i]
    for i in range(nb):
        if distance[i] == maximum:
            points[i] += 1
print(max(points))
            