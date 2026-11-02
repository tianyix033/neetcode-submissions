class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        mapping = {
            '0': 0,
            '1': 1,
            '2': 2,
            '3': 3,
            '4': 4,
            '5': 5,
            '6': 6,
            '7': 7,
            '8': 8,
            '9': 9
        }
        num1.removeprefix('0')
        num2.removeprefix('0')
        if not num1 or not num2:
            return 0
        if num1 in mapping and num2 in mapping:
            return str(mapping[num1] * mapping[num2])
        len1 = len(num1)
        len2 = len(num2)
        m = max(len1, len2) // 2
        front1 = num1[:len1 - m]
        front2 = num2[:len2 - m]
        back1 = num1[len1 - m:]
        back2 = num2[len2 - m:]
        return str(int(self.multiply(front1, front2)) * 10 ** (2 * m) + (int(self.multiply(front1, back2)) + int(self.multiply(front2, back1))) * 10 ** m + int(self.multiply(back1, back2)))