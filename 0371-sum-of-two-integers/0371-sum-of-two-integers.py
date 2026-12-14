import math
class Solution:
    def getSum(self, a: int, b: int) -> int:
        l=[]
        l.append(a)
        l.append(b)
        return int(math.log2(2**l[0] * 2**l[1]))