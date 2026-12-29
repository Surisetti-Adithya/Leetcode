class Solution:
    def singleNumber(self, a: list[int]) -> int:
        r=0
        for i in a:
            r^=i
        return r
        