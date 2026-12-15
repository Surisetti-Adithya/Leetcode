class Solution:
    def majorityElement(self, a: list[int]) -> list[int]:
        n = len(a)
        d={}
        r=[]
        for i in a :
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        for i in d:
            if d[i]>n//3:
                r.append(i)
        return r
            