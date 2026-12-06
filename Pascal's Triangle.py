import math

class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        s = [[1]]
        for i in range(1,numRows):
            c = [math.comb(i,k) for k in range(i + 1)]
            s.append(c)
        return s