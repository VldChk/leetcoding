"""
Codeforces 2278B - Stakes and Shapes  (Round 1131, Div. 3, virtual)
https://codeforces.com/contest/2278/problem/B

Alice plays Rock x times, Scissors y times and Paper z times, in an order Bob
doesn't know. Rock beats Scissors, Scissors beats Paper, Paper beats Rock, and
equal moves draw. Print a string of x + y + z moves for Bob that wins at least
as many rounds as Alice in every order. Any valid string is accepted.

Sample (x, y, z -> one valid answer):
  0, 0, 3 -> RPS
  1, 1, 2 -> SPSS

Solution idea:
  Bob repeats a single move, so Alice's order stops mattering. Pick the move
  that beats Alice's most frequent one: it wins that many rounds and loses only
  to a move Alice plays no more often. O(x + y + z) time.
"""
import sys


def solve(a: list[int]) -> str:
    mx = max(a)
    idx = a.index(mx)
    if idx == 0:
        return "P" * sum(a)
    elif idx == 1:
        return "R" * sum(a)
    else:
        return "S" * sum(a)


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        a = [int(x) for x in next(it).split()]
        out.append(solve(a))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2278/problem/B)
        # Any valid string is accepted, so check the rule. Bob repeats one move here,
        # so his wins and losses come straight from Alice's counts.
        beats = {'R': 'S', 'S': 'P', 'P': 'R'}
        for x, y, z in ((0, 0, 3), (1, 1, 2)):
            counts = {'R': x, 'S': y, 'P': z}
            s = solve([x, y, z])
            move = s[0]
            assert s == move * (x + y + z)
            assert counts[beats[move]] >= counts[beats[beats[move]]]
        print("2278b.py: all tests passed")
