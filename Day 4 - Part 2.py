import time
import hashlib

key = "iwrupvqb"

found = False
N = 0

start_time = time.time()
while not found:
    N += 1
    answer = key + str(N)
    signature = hashlib.md5(answer.encode())
    signature = signature.hexdigest()
    if signature[0:6] == "000000":
        found = True
end_time = time.time()

print("Answer =",N)
print("Time (in s) =", end_time - start_time)    
    