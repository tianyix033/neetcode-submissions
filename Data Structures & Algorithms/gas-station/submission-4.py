class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        start = 0
        length = len(gas)
        finished = False
        while start < length:
            curr_gas = gas[start] - cost[start]
            cur = start + 1
            if cur == length:
                finished = True
                cur = 0                
            while curr_gas >= 0 and cur != start:
                curr_gas += gas[cur] - cost[cur]
                cur = cur + 1
                if cur == length:
                    finished = True
                    cur = 0
            if curr_gas >= 0:
                return start
            if finished:
                return -1
            start = cur
        return -1
            
