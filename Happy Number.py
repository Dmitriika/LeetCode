class Solution:
    def isHappy(self, n):
        seen = set()
        while n != 1:
            if n in seen:
                return False
            seen.add(n)
            s = 0
            for d in str(n):
                s += int(d) ** 2
            n = s
        return True