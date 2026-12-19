class Solution:
    def myPow(self, x: float, n: int) -> float:


        temp = n
        ans = 1

        n = abs(n)
        while n > 0:
            if n %2 == 0:
                x = x * x
                n = n/2
            else:
                ans = ans * x
                n -= 1
        
        if temp > 0:

            return ans
        return 1/ans
        # if n == 0:
        #     return 1

        # if x == 0:
        #     return 0
        # def pov_calc(i,x,n):
        #     if i >= n:
        #         return x
            
        #     return x * pov_calc(i+1,x,n)

        
        # temp = n
        # temp = abs(temp)
        # ans =  pov_calc(1,x,temp)
        # if n > 0:
        #     return ans
        # else:
        #     return 1/ans
        