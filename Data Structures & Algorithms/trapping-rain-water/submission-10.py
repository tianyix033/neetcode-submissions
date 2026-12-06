class Solution:
    def trap(self, height: List[int]) -> int:
        left_max = [0] * len(height)
        for i, h in enumerate(height):
            left_max[i] = h if i == 0 else max(left_max[i - 1], h)

        right_max = [0] * len(height)
        for j in range(len(height) - 1, -1, -1):
            right_max[j] = height[j] if j == len(height) - 1\
            else max(right_max[j + 1], height[j])

        res = 0
        for i in range(len(height)):
            res += min(left_max[i], right_max[i]) - height[i]

        return res
        