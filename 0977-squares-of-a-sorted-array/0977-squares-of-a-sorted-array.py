class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        num=[]
        for i in range(len(nums)):
            nums[i]=nums[i]**2
            num.append(nums[i])
        return sorted(num)