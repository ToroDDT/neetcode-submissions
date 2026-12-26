class Solution:
    def arrangeCoins(self, n: int) -> int:
        coins = n
        row = 1
        total = 0
        while coins - row >= 0:
            coins -= row
            row += 1 
            total += 1
        return total