import sys
class Solution:
    def addToArrayForm(self, num: list[int], k: int) -> list[int]:
        sys.set_int_max_str_digits(0)
        num=''.join(map(str, num))
        n=int(num)
        return list(map(int, str(n+k)))