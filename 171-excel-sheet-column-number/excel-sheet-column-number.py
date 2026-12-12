class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        arr = []
        s = columnTitle
        not_a = 0
        for i in s:
            arr.append(i)
            if i != 'A':
                not_a += 1
        i = 0
        pov = len(arr) - 1
        answer = 0
        while i < len(arr):
            answer += (ord(arr[i]) - ord('A')+1) * 26 ** pov
            i += 1
            pov -= 1

        return answer

    

        