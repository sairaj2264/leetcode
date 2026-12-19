class Solution:
    def closestPrimes(self, left: int, right: int) -> list[int]:
        prime_marker = [1]* (right + 2)
        prime_marker[0] = 0
        prime_marker[1] = 0
        i = 2

        while i <= (right+ 1):
            if prime_marker[i] == 1:
                j = i * i
                while j <= (right + 1):
                    prime_marker[j] = 0
                    j += i
            i += 1
        
        primes = []
        for i in range (2, right + 1):
            if i >= left and i <= right and prime_marker[i] == 1:
                primes.append(i)

        diff = float('inf')
        pair = [-1, -1]

        for i in range(0 , len(primes) - 1):
            if primes[i+1] - primes[i] < diff:
                diff = primes[i+1] - primes[i]
                pair = [primes[i], primes[i+1]]
        
        return pair



        