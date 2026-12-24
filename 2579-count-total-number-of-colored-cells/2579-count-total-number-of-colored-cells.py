class Solution:
    def coloredCells(self, n: int) -> int:
        count=1
        if n==1:
            return count
        else:
            for i in range(1,n):
                a=i*4
                count+=a
            return count