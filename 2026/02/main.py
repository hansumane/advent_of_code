#!/usr/bin/env python3

from itertools import pairwise

COLORS = "roygbv"
COLORS2 = COLORS[0] + "".join(reversed(COLORS[1:]))


def calc_dist(f: str, t: str) -> int:
    dist = COLORS.index(t) - COLORS.index(f)
    if dist <= 0:
        dist += len(COLORS)
    return dist


def main():
    with open("input.txt", "r") as f:
        colors = f.read().strip()

    p1 = sum(calc_dist(f, t) for f, t in pairwise("r" + colors))

    colors = "".join(sorted(colors, key=lambda c: COLORS2.index(c)))
    p2 = sum(calc_dist(f, t) for f, t in pairwise("r" + colors))

    print("1)", p1)
    print("2)", p2)


if __name__ == "__main__":
    main()
