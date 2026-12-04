with open("day1/part1.txt", "r", encoding="utf-8") as file:
    content = [int(line) for line in file.read().splitlines()]

count = {}
freq = [[] for i in range(len(content) + 1)]

for n in content:
    count[n] = count.get(n, 0) + 1

for n, r in count.items():
    freq[r].append(n)

res = []
for i in range(len(freq) - 1, 0, -1):
    for n in freq[i]:
        res.append(n)
        if len(res) == 3:
            break

    if len(res) == 3:
        break

sum = 1
for n in res:
    sum *= n

print(sum)
