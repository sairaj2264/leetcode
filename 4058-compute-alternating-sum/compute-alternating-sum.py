class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        summ = 0
        arr = nums
        for i in range(0 , len(nums)):
            if i %2 == 0:
                summ += arr[i]
            else:
                summ -= arr[i]

        return summ