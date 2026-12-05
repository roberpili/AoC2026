with open("day2/day2.txt", "r", encoding="utf-8") as file:
    content = "".join(file.read().splitlines())


def part_one():
    lts = "roygbv"

    total = 0
    prev = 0

    for c in content:
        current = lts.index(c)
        if current > prev:
            total += current - prev
        else:
            total += (6 + current) - prev

        prev = current

    print(total)


if __name__ == "__main__":
    part_one()
