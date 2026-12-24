import math
class Solution:
    def findGCD(self, nums: list[int]) -> int:
        m1=min(nums)
        m2=max(nums)
        return(math.gcd(m2,m1))