from collections import Counter
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        c = Counter()
        for i,j in enumerate(nums):
            if c[j] > 0:
                return True
            c[j] += 1
            if i >= k:
                c[nums[i - k]] -= 1
        return False
