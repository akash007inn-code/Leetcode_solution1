class Solution:
    def isThree(self, n: int) -> bool:
        count=0
        for i in range(1,n+1):
            if n%i==0:
                count+=1
                if count==4:
                    break
        if count==3:
            return True
        if count>3 or count<3:
            return False