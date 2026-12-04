class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        res = 0
        for num in nums:
            if num - 1 in nums:
                continue
            length = 0
            while num in nums:
                num += 1
                length += 1
            res = max(length, res)

        return res
            