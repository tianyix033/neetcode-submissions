class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = [0, 0]
        size = 1
        for i in range(len(s)):
            j = 0
            while i - j >= 0 and i + j < len(s) and s[i - j] == s[i + j]:
                curr_size = 2 * j + 1
                if curr_size > size:
                    size = curr_size
                    res = [i - j, i + j]
                j += 1
            j = 0
            while i - j >= 0 and i + 1 + j < len(s) and s[i - j] == s[i + 1 + j]:
                curr_size = 2 * (j + 1)
                if curr_size > size:
                    size = curr_size
                    res = [i - j, i + 1 + j]
                j += 1

        return s[res[0]:res[1] + 1]
                
