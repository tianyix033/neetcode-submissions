class Solution:
    def longestPalindrome(self, s: str) -> str:
        dp = [[False] * len(s) for _ in range(len(s))]
        maxLen = 0
        res = [0, 0]
        for i in range(len(s) - 1, -1, -1):
            for j in range(i, len(s)):
                if j == i:
                    dp[i][j] = True
                elif (j - i == 1 or dp[i + 1][j - 1]) and s[i] == s[j]:
                    if maxLen < (j - i + 1):
                        maxLen = j - i + 1
                        res = [i, j]
                    dp[i][j] = True
        return s[res[0]:res[1] + 1]