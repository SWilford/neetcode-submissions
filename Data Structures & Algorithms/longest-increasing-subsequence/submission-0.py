class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}
        n = len(nums)

        def f(i):
            if i in memo:
                return memo[i]
            if i >= n:
                return 0

            lis = 1
            for j in range(i + 1, n):
                if nums[i] < nums[j]:
                    lis = max(lis, 1 + f(j))

            memo[i] = lis
            return lis

        lis = 1
        for i in range(n):
            lis = max(lis, f(i))
        return lis
            
