fichier = open('input.txt', 'r', encoding="utf-8")
message = fichier.readlines()

nice = 0
for line in message:
    vowels = 0
    for letter in line:
        if letter in "aeiou":
            vowels += 1
    double = 0
    for i in range(len(line) - 1):
        if line[i] == line[i+1]:
            double += 1
    bad = 0
    bads = ["ab", "cd", "pq", "xy"]
    for elt in bads:
        if elt in line:
            bad += 1
    if vowels >= 3 and double != 0 and bad == 0:
        nice += 1
 
print(nice)