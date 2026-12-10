class Solution:
    def calculateTime(self, keyboard: str, word: str) -> int:
        d = {}

        for i in range(len(keyboard)):
            d[keyboard[i]] =  i

        count = 0
        previous = 0
        for c in word:
            count += abs(previous - d[c])
            previous = d[c]
        return count
