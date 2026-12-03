class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        twenty_six = k
        twenty_five =  n - k
        answer = 1

        answer = (((26 ** twenty_six)%1000000007) * ((25 ** twenty_five )% 1000000007)) % 1000000007
        return answer