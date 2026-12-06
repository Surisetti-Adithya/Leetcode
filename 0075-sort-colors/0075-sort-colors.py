class Solution:
    def sortColors(self, a: list[int]) -> None:
        n=len(a)
        for i in range(n):
            for j in range(n-i-1):
                if a[j]>a[j+1]:
                    a[j],a[j+1] = a[j+1],a[j]
                    
        