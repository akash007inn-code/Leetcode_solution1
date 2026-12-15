class Solution:
    def countBadPairs(self, nums: list[int]) -> int:
        n=len(nums)
        tot=n*(n-1)//2
        good=0
        seen={}
        for i, num in enumerate(nums):
            diff=num-i
            same=seen.get(diff,0)
            good+=same
            seen[diff]=same+1
        return tot-good