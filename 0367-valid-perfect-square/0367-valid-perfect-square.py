class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        guess=num/2
        for i in range(100):
            guess=0.5*(guess+num/guess)
        n=round(guess)
        if n*n==num:
            return True
        else:
            return False