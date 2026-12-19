class Solution:
    def countPrimes(self, n: int) -> int:
        prime_marker = [1] * (n + 1)

        if n > 0:
            prime_marker[0] = 0
        
        if n > 1:
            prime_marker[1] = 0

        
        i = 2
        while i * i <= n:
            if prime_marker[i] == 1:
                j = i * i
                while j < n:
                    prime_marker[j] = 0
                    j = j + i
            i += 1

        counter = 0
        for i in range(2, n):
            if prime_marker[i] == 1:
                counter += 1

        return counter
        
                    

        