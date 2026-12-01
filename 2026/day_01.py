def get_frequency(data: list[int]) -> dict[int, int]:
    freq = {}
    for n in data:
        if freq.get(n):
            freq[n] = freq[n] + 1
        else:
            freq[n] = 1
    return freq


def main(data: list[int], reverse=False) -> int:
    frequency = get_frequency(data)
    first_3 = sorted(frequency.items(), key=lambda t: t[1], reverse=reverse)[0:3]
    total = 1
    for k, _ in first_3:
        total = total * k
    return total

def parse(is_example=False) -> list[int]:
    filename = "./day_01_input.txt"

    if is_example:
        filename = "./day_01_example.txt"

    with open(filename, "r") as f:
        return [int(l) for l in f]


if __name__ == "__main__":
    example = parse(is_example=True)
    data = parse()

    assert main(example, reverse=True) == 186276
    assert main(example) == 193050

    print("Part 1", main(data, reverse=True))
    print("Part 2", main(data))
