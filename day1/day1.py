from collections import Counter
from heapq import heappop, heappush

with open("day1/day1.txt", "r", encoding="utf-8") as file:
    content = [int(line) for line in file.read().splitlines()]


def part_one():
    count = {}
    freq = [[] for _ in range(len(content) + 1)]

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


def part_two():
    freq = Counter(content)
    h = []

    for r, n in freq.items():
        heappush(h, (n, r))

    res = []
    sum = 1
    while len(res) != 3:
        r, n = heappop(h)
        sum *= n
        res.append(n)

    print(sum)
    return sum


def main():
    part_one()
    part_two()


if __name__ == "__main__":
    main()
