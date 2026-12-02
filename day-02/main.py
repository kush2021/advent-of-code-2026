def main():
    lens = {
            "r": 0,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5
            }
    freqs = {
            "r": 0,
            "o": 0,
            "y": 0,
            "g": 0,
            "b": 0,
            "v": 0
            }
    current = "r"
    distance = 0

    with open("data/program.txt", "r") as f:
        l = f.readline()
        for c in l:
            if c not in lens:
                continue

            d = (lens[c] - lens[current]) % 6
            distance += 6 if d == 0 else d
            current = c

            freqs[c] += 1

    last = "r"
    max_dist = 0
    for way in ["r", "v", "b", "g", "y", "o"]:
        if freqs[way] > 0:
            d = (lens[way] - lens[last]) % 6
            max_dist += 6 if d == 0 else d
            max_dist += 6 * (freqs[way] - 1)
            last = way

    print("Part 1 Result:", distance)
    print("Part 2 Result:", max_dist)

if __name__ == "__main__":
    main()
