class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        n=sum(nums)
        num="".join(map(str, nums))
        l=list(map(int, str(num)))
        n1=sum(l)
        n2=n1-n
        if n2>0:
            return n2
        else:
            return -n2