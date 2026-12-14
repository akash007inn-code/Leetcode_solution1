class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        nums=sorted(nums)
        for i in range(len(nums)):
            if nums[i]==i:
                continue
            else:
                return i
        else:
            return n