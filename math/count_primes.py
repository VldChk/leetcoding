"""
LeetCode 204 - Count Primes (Medium)
https://leetcode.com/problems/count-primes/

Given an integer n, return the number of prime numbers strictly less than n.

Example:
  n = 10 -> 4  (2, 3, 5, 7)
  n = 0  -> 0
  n = 1  -> 0

Solution idea:
  Sieve of Eratosthenes. For each prime i up to sqrt(n), mark i*i, i*i + i, ...
  as composite with one slice assignment, which is much faster in Python than
  an element-by-element loop. The answer is the number of entries still True.
  O(n log log n) time, O(n) space.
"""
class Solution:
    def countPrimes(self, n: int) -> int:
        if n < 3:
            return 0
        sieve = [True] * n
        sieve[0] = sieve[1] = False
        for i in range(2, int(n**0.5)+1):
            if sieve[i]:
                sieve[i*i::i] = [False] * ((n - 1 - i*i)//i + 1)
        return sum(sieve)


if __name__ == "__main__":
    s = Solution()

    assert s.countPrimes(10) == 4
    assert s.countPrimes(0) == 0
    assert s.countPrimes(1) == 0

    print("count_primes.py: all tests passed")
