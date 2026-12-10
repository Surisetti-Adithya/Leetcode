class Solution:
    def maximumWealth(self, a: list[list[int]]) -> int:
        s=m=0
        for i in a:
            s=0
            for j in i:
                s+=j
            if m<s:
                m=s
        return m
