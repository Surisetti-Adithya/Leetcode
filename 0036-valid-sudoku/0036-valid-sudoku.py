class Solution:
    def isValidSudoku(self, b: list[list[str]]) -> bool:
        r = [set() for i in range(9)]
        c = [set() for j in range(9)]
        box = [set() for k in range(9)]

        for i in range(9):
            for j in range(9):
                v = b[i][j]
                if v=='.':
                    continue
                bi = (i//3) + (j//3)*3

                if v in r[i] or v in c[j] or v in box[bi]:
                    return False
                
                r[i].add(v)
                c[j].add(v)
                box[bi].add(v)
        return True