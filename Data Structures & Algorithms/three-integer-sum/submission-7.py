class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sums = []
        nums.sort()

        for i in range(len(nums)):
            cur = nums[i]

            if cur > 0:
                break;

            if i > 0 and cur == nums[i - 1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:
                target = cur + nums[left] + nums[right]

                if target < 0:
                    left += 1
                elif target > 0:
                    right -= 1
                else:
                    sums.append([cur, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
                
        return sums