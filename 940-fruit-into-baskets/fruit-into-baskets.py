class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        hm = {}

        left = 0
        right = 0
        maxx = 0


        count = 0
        while right < len(fruits):
            fruit = fruits[right]
            hm[fruit] = hm.get(fruit, 0) + 1
            count += 1
            while len(hm) > 2:
                hm[fruits[left]] -= 1
                count -= 1
                if hm[fruits[left]] <= 0:
                    hm.pop(fruits[left])
                left += 1
            
            right += 1
            maxx = max(maxx, count)

        
        return maxx
            

        