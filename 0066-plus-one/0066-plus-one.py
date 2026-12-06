class Solution:
    def plusOne(self, a: List[int]) -> List[int]:
        n=len(a)
        if a[n-1]!=9:
            a[n-1]+=1
            return a
        else :
            a[n-1]=10
            for i in range(n-1):
                if a[n-i-1]==10:
                    a[n-i-1]=0
                    a[n-i-2]+=1
            if a[0]==10:
                a[0]=0
                a.insert(0,1)
            return a
