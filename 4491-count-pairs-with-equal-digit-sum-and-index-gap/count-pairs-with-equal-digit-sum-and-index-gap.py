class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        from collections import defaultdict

        def search(j, arr):
            temp = arr[j]
            target = temp + d
            low = j
            high = len(arr) - 1

            ans = -1
            while low <= high:
                mid = (low + high)//2
                if arr[mid] >= target:
                    ans = mid
                    high = mid - 1
                
                elif arr[mid] < target:
                    low = mid + 1


            return ans


        if len(nums) == 0:
            return 0
        hm = defaultdict(list)

        def summer(a):
            summ = 0

            while a > 0:
                temp = a % 10
                a = a//10
                summ += temp
            return summ

        for i in range(0 , len(nums)):
            element = nums[i]
            temp = summer(element)
            hm[temp].append(i)

        ans = 0
        for i in hm:
            arr = hm[i]
            n = len(arr)
            for j in range(0 ,len(arr)):
                # for k in range(j+1 , len(arr)):
                idx = search(j, arr)
                if idx == -1:
                    break
                else:
                    ans = ans + (n - idx) 
        # print(hm)
        return ans
                        
                        
                    
        
        