class Solution:
    def twoSum(self, nums, target):
        s=[]
        for i in range(len(nums)):
            if target - nums[i] in s:
                return [s.index(target - nums[i]),i]
            s.append(nums[i])
