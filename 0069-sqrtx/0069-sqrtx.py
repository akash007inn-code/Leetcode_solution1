class Solution:
    def mySqrt(self, x: int) -> int:
        if x>0:
            guess=x/2
            for i in range(100):
                guess=0.5*(guess+x/guess)
            return int(guess)
        else:
            return x