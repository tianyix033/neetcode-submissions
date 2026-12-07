import sys
sys.setrecursionlimit(10000)
class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        other = s[::-1]
        cache = {}        
        
        def helper(idx1, idx2):
            if (idx1, idx2) in cache:
                return cache[(idx1, idx2)]
            if idx1 >= len(s) or idx2 >= len(other):
                return 0
            elif s[idx1] == other[idx2]:
                res = helper(idx1 + 1, idx2 + 1) + 1
            else:
                res = max(helper(idx1, idx2 + 1), helper(idx1 + 1, idx2))
            cache[(idx1, idx2)] = res
            return res

        return helper(0, 0)
        # bbbab
        # babbb