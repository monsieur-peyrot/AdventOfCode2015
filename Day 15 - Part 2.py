fichier = open('input.txt','r')
msg = fichier.readlines()
name = []
capacity = []
durability = []
flavor = []
texture = []
calories = []
for elt in msg:
    elt = elt.split()
    name.append(elt[0][0:len(elt[0])-1])
    capacity.append(int(elt[2][0:len(elt[2])-1]))
    durability.append(int(elt[4][0:len(elt[4])-1]))
    flavor.append(int(elt[6][0:len(elt[6])-1]))
    texture.append(int(elt[8][0:len(elt[8])-1]))
    calories.append(int(elt[10]))
liste = []
N = 100
for a in range(N+1):
    for b in range(N+1):
        for c in range(N+1):
            for d in range(N+1):
                if a + b + c + d == N:
                    liste.append([a,b,c,d])
maximum = 0
for ligne in liste:
    cap = 0
    dur = 0
    fla = 0
    tex = 0
    cal = 0
    for i in range(len(ligne)):
        cap += ligne[i] * capacity[i]
        dur += ligne[i] * durability[i]
        fla += ligne[i] * flavor[i]
        tex += ligne[i] * texture[i]
        cal += ligne[i] * calories[i]
    if cap<0:
        cap = 0
    if dur < 0:
        dur = 0
    if fla < 0:
        fla = 0
    if tex < 0:
        tex = 0
    score = cap * dur * fla * tex
    if cal == 500 and score > maximum:
        maximum = score
        ligne_max = [ligne, cap, dur, fla, tex]
print(maximum)