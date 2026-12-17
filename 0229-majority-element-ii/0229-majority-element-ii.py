class Solution:
    def majorityElement(self, a: list[int]) -> list[int]:
        n = len(a)
        d={}
        for i in a :
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        a=[]
        for i in d:
            if d[i]>n//3:
                a.append(i)
        return a
            