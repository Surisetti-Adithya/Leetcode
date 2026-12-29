class NumArray:

    def __init__(self, a: list[int]):
        self.p = [0]

        for i in a:
            self.p.append(self.p[-1] + i)

    def sumRange(self, l: int, r: int) -> int:
        return self.p[r+1] - self.p[l]