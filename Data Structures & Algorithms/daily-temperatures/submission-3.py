class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        
        for i in range(len(temperatures), -1, -1):
            j = i + 1
            while j < len(temperatures) and temperatures[i] >= temperatures[j] and res[j]:
                j += res[j]
            if j < len(temperatures) and temperatures[j] > temperatures[i]:
                res[i] = j - i

        return res