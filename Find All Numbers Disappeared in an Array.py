class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        nums1 = set(nums)
        c = []
        for i in range(1,len(nums)+1):
            if i not in nums1:
                c.append(i)
        return c