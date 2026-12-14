class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        diff=list(t)
        for i in s:
            diff.remove(i)
        return diff[0]