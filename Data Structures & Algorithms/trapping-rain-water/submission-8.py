class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        left_max = height[left]
        right_max = height[right]
        res = 0
        while left < right:
            if height[left] < height[right]:
                res += max(0, left_max - height[left])
                left += 1
                left_max = max(left_max, height[left])
            else:
                res += max(0, right_max - height[right])
                right -= 1
                right_max = max(right_max, height[right])
        
        return res