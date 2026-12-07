class Solution:
    def find132pattern(self, nums: list[int]) -> bool:
        stack = []
        second = float('-inf')

        for i in reversed(nums):
            if i < second:
                return True

            while stack and i > stack[-1]:
                second = stack.pop()

            stack.append(i)

        return False