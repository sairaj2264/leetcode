class Solution:
    def largestOddNumber(self, num: str) -> str:

        i = len(num) - 1

        ans = []
        while i >= 0:
            if int(num[i])%2 != 0:
                while i >= 0:
                    ans.append(num[i])
                    i -= 1

            i-=1
        
        ans = ans[::-1]
        ans = ''.join(ans)
        return ans


        