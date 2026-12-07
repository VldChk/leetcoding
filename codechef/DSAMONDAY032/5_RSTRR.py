"""
CodeChef RSTRR - Rearrange the String  (Monday Munch, DSA Challenge 032)
https://www.codechef.com/DSAMONDAY032/problems/RSTRR

Rearrange the lowercase string S so that no two neighbouring characters are
equal. Print any valid rearrangement, or -1 if there is none.
T <= 10^5, total length <= 10^6.

Samples (S -> one valid answer):
  aabbc -> abcab
  zzzzx -> -1
  k     -> k
  aabb  -> abab

Solution idea:
  If the most frequent letter fills more than (n+1)//2 places it is
  impossible. Otherwise write the letters, most frequent first, into
  positions 0, 2, 4, ... and then 1, 3, 5, ... O(n) time and space.
"""
import sys
from collections import Counter
def solve(s: str) -> str:
    n = len(s)
    counts = Counter(s).most_common()
    if counts[0][1] > (n + 1) // 2:
        return "-1"

    result = [""] * n
    index = 0
    for char, count in counts:
        for _ in range(count):
            result[index] = char
            index += 2
            if index >= n:
                index = 1

    return "".join(result)


def main(data: str) -> None:
    lines = data.split()
    for s in lines[1:int(lines[0]) + 1]:
        print(solve(s))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples; any valid rearrangement is accepted
        for s in ("aabbc", "k", "aabb"):
            r = solve(s)
            assert sorted(r) == sorted(s) and all(a != b for a, b in zip(r, r[1:]))
        assert solve("zzzzx") == "-1"
        print("5_RSTRR.py: all tests passed")
