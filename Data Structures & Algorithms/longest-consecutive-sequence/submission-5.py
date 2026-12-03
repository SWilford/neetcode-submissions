class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        longest = 1
        nums = set(nums)
        for n in nums:
            if n - 1 not in nums:
                length = 1
                while(n + length) in nums:
                    length += 1
                longest = max(length, longest)
            
        return longest