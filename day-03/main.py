from itertools import permutations

def main():
    trees = set()
    with open("data/forest.txt", "r") as f:
        for i, line in enumerate(f):
            for j, space in enumerate(line):
                if space == "#":
                    trees.add((i, j))

    sqs = 0
    rot_sqs = 0
    for t1, t2 in permutations(trees, 2):
        dx = t2[0] - t1[0]
        dy = t2[1] - t1[1]

        t3 = (t2[0] - dy, t2[1] + dx)
        t4 = (t1[0] - dy, t1[1] + dx)

        if t3 in trees and t4 in trees:
            rot_sqs += 1
            if dx == 0 or dy == 0:
                sqs += 1

    print("Part 1 Result:", sqs // 4)
    print("Part 2 Results:", rot_sqs // 4)

if __name__ == "__main__":
    main()
