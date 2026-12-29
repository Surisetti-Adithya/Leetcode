class Solution:
    def singleNumber(self, a: list[int]) -> int:
        d={}
        r = 0
        for i in a:
            if i not in d:
                d[i] = 1
            else:
                d[i] += 1
        for i in d:
            if d[i] == 1:
                return i