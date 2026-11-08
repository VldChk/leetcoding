"""
Codeforces 2275B - Did Not Go to Print  (Round 1125, Div. 3)  [rating 800]
https://codeforces.com/contest/2275/problem/B

A printer receives n commands for documents 1..n, the i-th being one of:
  '1' - document i goes on top of the memory stack.
  '2' - if memory is non-empty, the top document is printed and removed;
        otherwise document i itself is printed.
  '3' - document i is printed.
List the documents that were never printed, in increasing order.

Sample (s -> unprinted documents):
  12     -> 2
  13     -> 1
  23     -> (none)
  112332 -> 3 6
  112    -> 1 3
  211213 -> 2 4 5

Solution idea:
  Simulate the memory with a stack. A '2' that finds the stack non-empty
  prints the popped document instead of document i, so i joins the result.
  A '2' on an empty stack and every '3' print their own document. Whatever
  is still on the stack at the end was never printed either. O(n log n)
  because of the final sort.
"""
import sys


def solve(n:int, s:str) -> tuple[str, int]:
    res = []
    stack = []
    for i, char in enumerate(s, start=1):
        if char == '1':
            stack.append(i)
        elif char == '2':
            if stack:
                stack.pop()
                res.append(i) # the index i is skipped
        else:
            continue
    res.extend(stack)
    res.sort()

    return (" ".join(map(str, res)), len(res))


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        s = next(it).strip()
        res = solve(n, s)
        out.append(str(res[1]))
        out.append(res[0])
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2275/problem/B)
        assert solve(2, "12") == ("2", 1)
        assert solve(2, "13") == ("1", 1)
        assert solve(2, "23") == ("", 0)
        assert solve(6, "112332") == ("3 6", 2)
        assert solve(3, "112") == ("1 3", 2)
        assert solve(6, "211213") == ("2 4 5", 3)
        print("2275b.py: all tests passed")
