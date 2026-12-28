class Solution:
    def mirrorDistance(self, n: int) -> int:
        l=list(map(int, str(n)))
        l.reverse()
        num=''.join(map(str, l))
        return abs(int(num)-n)