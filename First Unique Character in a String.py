from collections import Counter

class Solution:
    def firstUniqChar(self, s: str) -> int:
        k = Counter(s)
        for i in k:
            if k[i] == 1:
                return s.index(i)
        return -1
