class Solution:
    def merge(self, a: list[int], m: int, b: list[int], n: int) -> None:
        k=m+n-1
        i=m-1
        j=n-1
        while i>=0 and j>=0:
            if a[i]>b[j]:
                a[k] = a[i]
                i-=1
            else:
                a[k] = b[j]
                j-=1
            k-=1
        while j >= 0:
            a[k] = b[j]
            j -= 1
            k -= 1