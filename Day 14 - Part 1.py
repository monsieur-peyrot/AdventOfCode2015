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
duree = 2503
distance = []
for i in range(nb):
    cycle = temps[i] + repos[i]
    nb_cycles = duree // cycle
    temps_vol = nb_cycles * temps[i]
    temps_vol = temps_vol + min(temps[i], duree - nb_cycles * cycle)
    distance.append(temps_vol * vitesse[i])
print(max(distance))
