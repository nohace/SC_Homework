import sys
import random
from input_stuff import get_data


enc = []
for x in range(256):
    enc.append(x)
random.seed("default")
random.shuffle(enc)




dec = []
for x in range(256):
    dec.append(0)
for x in range(256):
    dec[enc[x]] = x




mode = None
inp = None
out = None
i = 1
while i < len(sys.argv):
    if sys.argv[i] == "-e":
        mode = "enc"
    elif sys.argv[i] == "-d":
        mode = "dec"
    elif sys.argv[i] == "-o":
        i = i + 1
        if i < len(sys.argv):
            out = sys.argv[i]
    else:
        inp = sys.argv[i]
    i = i + 1

if mode == None or inp == None or out == None:
    sys.exit(1)





data = get_data(inp)
result = []
if mode == "enc":
    for x in range(len(data)):
        result.append(enc[data[x]])
else:
    for x in range(len(data)):
        result.append(dec[data[x]])

f = open(out, "wb")
f.write(bytes(result))
f.close()
