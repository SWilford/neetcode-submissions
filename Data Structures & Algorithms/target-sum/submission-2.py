class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        sumWays = {} #Sum:Ways to make that sum
        sumWays[0] = 1

        for num in nums:
            nextSumWays = {}

            for currentSum, ways in sumWays.items():
                nextAdd = currentSum + num
                nextSub = currentSum - num
                if nextAdd in nextSumWays:
                    nextSumWays[nextAdd] += ways
                else:
                    nextSumWays[nextAdd] = ways
                if nextSub in nextSumWays:
                    nextSumWays[nextSub] += ways
                else:
                    nextSumWays[nextSub] = ways
            sumWays = nextSumWays

        if target in sumWays:
            return sumWays[target]
        return 0