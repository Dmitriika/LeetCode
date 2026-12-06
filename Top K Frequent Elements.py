from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        dn = Counter(nums)
        v = dn.most_common(k)
        d = []
        for i in range(k):
            d.append(v[i][0])
        return d