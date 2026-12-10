class Solution:
    def trap(self, height: List[int]) -> int:
        water = 0

        left = 0
        right = len(height) - 1

        highLeft = height[left]
        highRight = height[right]

        while left < right:
            if highLeft < highRight:
                left += 1
                highLeft = max(highLeft, height[left])
                water += highLeft - height[left]

            else:
                right -= 1
                highRight = max(highRight, height[right])
                water += highRight - height[right]

        return water