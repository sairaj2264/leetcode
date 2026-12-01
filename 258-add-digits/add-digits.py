class Solution:
    def addDigits(self, num: int) -> int:

        while num > 9:
            sum1 = 0

            arr = []
            temp = num
            while temp > 0:
                digit = temp %10
                sum1 += digit
                temp = temp//10

            num = sum1

        return num
            

        