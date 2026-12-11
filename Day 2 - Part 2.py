fichier = open('input.txt', 'r', encoding="utf-8")
message = fichier.readlines()

total = 0

for ligne in message:
    l, w, h = ligne.strip().split("x")
    l = int(l)
    w = int(w)
    h = int(h)
    volume = l * w * h
    dimensions = [l, w, h]
    dimensions.sort()
    total += 2 * (dimensions[0] + dimensions[1]) + volume

print(total)