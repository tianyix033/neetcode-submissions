class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = right = 0
        flips = 0
        res = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                flips += 1
                while flips > k:
                    res = max(res, right - left)
                    if nums[left] == 0:
                        flips -= 1
                    left += 1
        return max(res, len(nums) - left)