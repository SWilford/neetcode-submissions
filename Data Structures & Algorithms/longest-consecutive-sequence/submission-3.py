class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        best = 1
        nums = set(nums)
        for n in nums:
            if n - 1 not in nums:
                length = 1;
                while n + length in nums:
                    length += 1
                if length > best:
                    best = length
        return best
