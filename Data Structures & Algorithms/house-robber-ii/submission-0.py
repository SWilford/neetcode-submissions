class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        memo = {}

        if n == 1:
            return nums[0]

        def f(i, robLast):
            limit = n
            if not robLast:
                limit = n - 1
            if i >= limit:
                return 0
            if (i, robLast) in memo:
                return memo[(i, robLast)]
            
            memo[(i, robLast)] = max(f(i + 1, robLast), nums[i] + f(i + 2, robLast))
            return memo[(i, robLast)]

        return max(f(0, False), f(1, True))

            