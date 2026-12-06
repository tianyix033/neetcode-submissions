class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0        
        front = len(height)
        back = 0
        for i in range(len(height) - 1):
            if height[i] > height[i + 1]:
                front = i
                break
        for i in range(len(height) - 1, 0, -1):
            if height[i] > height[i - 1]:
                back = i
                break
        for right in range(front + 1, len(height)):
            if height[right] >= height[front]:
                curr = front + 1
                while curr < right:
                    res += height[front] - height[curr]
                    curr += 1
                front = right
        for left in range(back - 1, -1, -1):
            if height[left] > height[back]:
                curr = back - 1
                while curr > left:
                    res += height[back] - height[curr]
                    curr -= 1
                back = left

        return res
            