class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        hm = {}

        i = 0
        j = 0
        maxx = 0
        while j < len(s):
            char = s[j]
            temp = hm.get(char,-1)
            if temp == -1:
                hm[char] = j
                maxx = max(maxx, (j-i+1))
            else:
                while i < j and hm.get(char,-1) != -1:
                    char2 = s[i]
                    hm.pop(char2)
                    i += 1
                hm[s[j]] = j
            j+=1
        
        return maxx

        