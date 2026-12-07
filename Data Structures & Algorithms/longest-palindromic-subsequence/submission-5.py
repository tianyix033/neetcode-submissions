class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        other = s[::-1]
        dp = [0] * (len(s) + 1) 
        for i in range(len(s) - 1, -1, -1):
            old_corner = 0
            for j in range(len(s) - 1, -1, -1):
                if s[i] == other[j]:
                    temp = old_corner
                    old_corner = dp[j]
                    dp[j] = temp + 1
                else:
                    old_corner = dp[j]
                    dp[j] = max(dp[j], dp[j + 1])

        return dp[0]
        # bbbab
        # babbb
        # 111110
        # 