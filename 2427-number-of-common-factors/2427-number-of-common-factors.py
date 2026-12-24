class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        count=0
        if a<b:
            m1=a
        else:
            m1=a
        for i in range(1,m1+1):
            if b%i==0 and a%i==0:
                count+=1
        return count