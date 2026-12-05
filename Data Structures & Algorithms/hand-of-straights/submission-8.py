from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        counter = Counter(hand)
        for curr in hand:
            num = curr
            while counter[num - 1]:
                num -= 1
            while num <= curr and counter[curr]:
                if counter[num]:
                    amount = counter[num]
                    for i in range(groupSize):
                        if counter[num + i] <= 0:
                            return False
                        counter[num + i] -= amount
                num += 1
        
        return True