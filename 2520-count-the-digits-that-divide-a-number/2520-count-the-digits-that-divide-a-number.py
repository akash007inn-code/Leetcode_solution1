class Solution:
    def countDigits(self, num: int) -> int:
        l=list(map(int, str(num)))
        count=0
        for i in range(len(l)):
            if num%l[i]==0:
                count+=1
        return count