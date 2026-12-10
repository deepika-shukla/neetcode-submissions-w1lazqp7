class Solution:
    def arrangeCoins(self, n: int) -> int:
        i = 1
        row = 0

        while n-i >= 0:
            n -= i
            row += 1
            i += 1
        
        return row
