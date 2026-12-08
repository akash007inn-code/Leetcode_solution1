class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        Total=0
        n=len(nums)
        if n>1:
            for i in range(n):
                if n%(i+1)==0:
                    Total+=nums[i]*nums[i]
            return Total
        else:
            return nums[0]*nums[0]