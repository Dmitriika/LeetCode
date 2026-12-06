from collections import defaultdict

class Solution:
    def isAnagram(self,s,t):
        if len(s) != len(t):
            return False
        count = defaultdict(int)
        for i in s:
            count[i] += 1
        for i in t:
            count[i] -= 1
            if count[i] < 0:
                return False
        return True