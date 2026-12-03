class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        permutations = []
        
        def backtrack(perm, used):
            if len(perm) == len(nums):
                permutations.append(perm.copy())
                return
            for i in range(len(nums)):
                if i not in used:
                    perm.append(nums[i])
                    used.add(i)
                    backtrack(perm, used)
                    perm.pop()
                    used.remove(i)

        used = set()
        backtrack([], used)
        return permutations


