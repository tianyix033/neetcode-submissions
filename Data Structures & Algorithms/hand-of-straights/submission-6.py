from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        counter = Counter(hand)
        nums = list(counter.keys())
        nums.sort()
        for num in nums:
            while counter[num]:
                for i in range(groupSize):
                    if (num + i) in counter and counter[num + i] > 0:
                        counter[num + i] -= 1
                    else:
                        return False
        return True

