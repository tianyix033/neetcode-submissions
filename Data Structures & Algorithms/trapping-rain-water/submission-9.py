class Solution:
    def trap(self, height: List[int]) -> int:
        stack = []
        res = 0
        for i in range(len(height)):
            while stack and height[stack[-1]] <= height[i]:
                mid = stack.pop()
                if stack:
                    left = stack[-1]
                    res += (min(height[left], height[i]) - height[mid]) * (i - left - 1)
            stack.append(i)
        
        return res