import heapq
import math
from collections import Counter

def main():
    with open("data/ids.txt", "r") as f:
        counts = Counter(int(line) for line in f if line.strip())

    top_3 = heapq.nlargest(3, counts.items(), key=lambda item: item[1])
    bot_3 = heapq.nsmallest(3, counts.items(), key=lambda item: item[1])

    print("Part 1 Result:", math.prod(num for num, _ in top_3))

    print("Part 2 Result:", math.prod(num for num, _ in bot_3))

if __name__ == "__main__":
    main()
