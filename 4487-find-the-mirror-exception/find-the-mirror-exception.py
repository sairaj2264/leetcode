class Solution:
    def findMirrorException(self, nums: list[int]) -> int:

        s = set()
        reversed = []
        for i in range(0 , len(nums)):
            element = nums[i]
            s.add(element)

            temp = list(str(element))
            temp = temp[::-1]
            temp = int(''.join(temp))
            reversed.append(temp)

        for i in range(len(reversed)):
            if reversed[i] not in s:
                return nums[i]

        return -1
        