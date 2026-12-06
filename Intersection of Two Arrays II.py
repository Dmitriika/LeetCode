from collections import Counter

class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        cnt1 = Counter(nums1)
        lst = []
        for i in nums2:
            if cnt1[i] > 0:
                lst.append(i)
                cnt1[i] -=1
        return lst
    