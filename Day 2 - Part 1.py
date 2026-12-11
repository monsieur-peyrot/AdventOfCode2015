fichier = open('input.txt', 'r', encoding="utf-8")
message = fichier.readlines()

total = 0

for ligne in message:
    l, w, h = ligne.strip().split("x")
    l = int(l)
    w = int(w)
    h = int(h)
    side1 = l * w
    side2 = w * h
    side3 = l * h
    mini = min(side1, side2, side3)
    total += 2 * (side1 + side2 + side3) + mini

print(total)