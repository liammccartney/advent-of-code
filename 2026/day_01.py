EXAMPLE = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


def freq(data: list[int]) -> dict[int, int]:
    freq = {}
    for n in data:
        if freq.get(n):
            freq[n] = freq[n] + 1
        else:
            freq[n] = 1
    return freq

def part_1(data: list[int]) -> int:
    frequency = freq(data)
    top_3 = sorted(frequency.items(), key=lambda t: t[1], reverse=True)[0:3]
    total = 1
    for k, _ in top_3:
        total = total * k
    return total

def part_2(data: list[int]) -> int:
    frequency = freq(data)
    top_3 = sorted(frequency.items(), key=lambda t: t[1])[0:3]
    total = 1
    for k, _ in top_3:
        total = total * k
    return total

def parse() -> list[int]:
    with open('./day_01_input.txt', 'r') as f:
        return [int(l) for l in f]



if __name__ == "__main__":
    data = parse()
    print('Part 1', part_1(data))
    print('Part 2', part_2(data))
