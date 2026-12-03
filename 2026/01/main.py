#!/usr/bin/env python3

from collections import Counter
from operator import itemgetter


def main():
    with open("input.txt", "r") as f:
        ids = [int(l) for line in f if (l := line.strip())]
    ids = sorted(Counter(ids).items(), key=itemgetter(1), reverse=True)
    print("1)", ids[0][0] * ids[1][0] * ids[2][0])
    print("2)", ids[-1][0] * ids[-2][0] * ids[-3][0])


if __name__ == "__main__":
    main()
