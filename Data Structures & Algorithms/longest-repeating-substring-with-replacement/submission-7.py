class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        mp = defaultdict(int)
        left = 0
        maxf = 0
        for right in range(len(s)):
            mp[s[right]] += 1
            maxf = max(maxf, mp[s[right]])
            if right - left - maxf + 1 > k:
                mp[s[left]] -= 1
                left += 1
            
            res = max(res, right - left + 1)

        return res