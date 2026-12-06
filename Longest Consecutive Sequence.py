class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        best = 0
        for i in s:
            if i - 1 not in s:
                k = 1
                while i + k in s:
                    k += 1
                if k > best:
                    best = k
        return best