class Solution:
    def trap(self, height: List[int]) -> int:
        res=  0
        l, r = 0, len(height) - 1
        maxLeft, maxRight = height[l], height[r]

        while l < r:
            if maxLeft < maxRight:
                maxLeft = max(maxLeft, height[l + 1])
                res += maxLeft - height[l + 1]
                l += 1
            else:
                maxRight = max(maxRight, height[r - 1])
                res += maxRight - height[r - 1]
                r -= 1
        return res
        