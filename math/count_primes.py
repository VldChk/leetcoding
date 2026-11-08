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
