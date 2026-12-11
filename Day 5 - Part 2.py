fichier = open('input.txt', 'r', encoding="utf-8")
message = fichier.readlines()

nice = 0
for line in message:
    pair = 0
    for i in range(len(line)-2):
        word = line[i:i+2]
        for j in range(i+2, len(line)-1):
            if word == line[j:j+2]:
                pair += 1
    trio = 0
    for i in range(len(line)-2):
        if line[i] == line[i+2]:
            trio += 1
    if pair != 0 and trio != 0:
        nice += 1
 
print(nice)