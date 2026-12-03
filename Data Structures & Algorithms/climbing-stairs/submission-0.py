class Solution:
    def climbStairs(self, n: int) -> int:

        backOne = 1
        backTwo = 1

        for i in range(n - 1):
            nextStep = backOne + backTwo
            backTwo = backOne
            backOne = nextStep

        return backOne