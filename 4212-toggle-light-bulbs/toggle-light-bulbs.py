class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        arr = [0] * 101

        for i in range(0 , len(bulbs)):
            element = bulbs[i]
            if arr[element] == 0:
                arr[element] = 1
            else:
                arr[element] = 0

        ans = []

        for i in range(0 , len(arr)):
            if arr[i] != 0:
                ans.append(i)
        
        return ans