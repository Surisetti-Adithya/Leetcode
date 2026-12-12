class Solution:
    def maxProfit(self, a: list[int]) -> int:
        m=a[0]
        r=0
        for i in range(1,len(a)):
            p=0
            if m>a[i]:
                m=a[i]
            else:
                p = a[i]-m
                if p>r:
                    r=p
        return r