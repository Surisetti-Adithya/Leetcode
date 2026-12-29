class NumArray:

    def __init__(self, n: list[int]):
        self.n = n

    def sumRange(self, l: int, r: int) -> int:
        s=0
        while l<=r:
            s += self.n[l]
            l+=1
        return s


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)