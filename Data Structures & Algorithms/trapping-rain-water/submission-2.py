class Solution:
    def trap(self, height: List[int]) -> int:
        

        leftMax = rightMax = 0

        l, r = 0, len(height) - 1
        water = 0
        while l < r:

            leftMax = max(leftMax, height[l])
            rightMax = max(rightMax, height[r])

            if leftMax < rightMax:
                water += leftMax - height[l]
                l += 1
            else:
                water += rightMax - height[r]
                r -= 1

        return water