from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        s = defaultdict(list)
        for i in strs:
            key = "".join(sorted(i))
            s[key].append(i)
        return list(s.values())