class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        mydict = {}
        for num in nums:
            if num + 1 in mydict and num - 1 in mydict:
                mydict[num] = [mydict[num - 1][0], mydict[num + 1][1]]
                mydict[mydict[num][0]][1] = mydict[num][1]
                mydict[mydict[num][1]][0] = mydict[num][0]
            elif num - 1 in mydict:
                mydict[num] = [mydict[num - 1][0], num]
                mydict[mydict[num][0]][1] = num
            elif num + 1 in mydict:
                mydict[num] = [num, mydict[num + 1][1]]
                mydict[mydict[num][1]][0] = num
            else:
                mydict[num] = [num, num]
        res = 0
        for num in nums:
            res = max(res, mydict[num][1] - mydict[num][0] + 1)

        return res