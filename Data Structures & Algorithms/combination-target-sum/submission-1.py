class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combinations = []
        
        def backtrack(i, currentList, total):
            if total == target:
                combinations.append(currentList.copy())
                return
            if i == len(nums) or total > target:
                return
            
            currentList.append(nums[i])
            backtrack(i, currentList, total + nums[i])
            currentList.pop()
            backtrack(i + 1, currentList, total)
        
        backtrack(0, [], 0)
        return combinations