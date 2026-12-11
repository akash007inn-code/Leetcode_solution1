class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        n=len(digits)
        for i in range(n):
            digits=''.join(map(str, digits))
        l = int(digits)+1
        t=list(map(int, str(abs(l))))
        return t