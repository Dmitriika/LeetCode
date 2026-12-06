class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        sums = {0:1}
        c = 0
        a = 0
        for i in nums:
            c +=i
            if c - k in sums:
                a+=sums[c - k]
            sums[c] = sums.get(c,0) + 1
        return a