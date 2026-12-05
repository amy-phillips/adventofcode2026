import numpy

with open("day1input.txt","r") as f:
    input = f.read()

# count the number of occurences of each id
ids = dict()
for line in input.split('\n'):
    id = int(line)
    if id in ids:
        ids[id]+=1
    else:
        ids[id]=1

sorted_ids = sorted(ids.items(), key=lambda item: item[1], reverse=True)

print(sorted_ids)

result = 1
for i in range(3):
    result *= sorted_ids[i][0]

print(result)