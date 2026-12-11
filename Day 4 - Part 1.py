import hashlib

key = "iwrupvqb"

found = False
N = 0

while not found:
    N += 1
    answer = key + str(N)
    signature = hashlib.md5(answer.encode())
    signature = signature.hexdigest()
    if signature[0:5] == "00000":
        found = True

print(N)
    
    