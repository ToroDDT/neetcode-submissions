class Solution:
    def maximumCandies(self, candies: List[int], k: int) -> int:
        if sum(candies) < k:
            return 0

        low, high = 1, max(candies) + 1
        res = 0

        def giveCandies(size: int) -> bool:
            children = 0
            for pile in candies:
                children += pile // size
            return children >= k

        while low < high:
            amount = low + (high - low) // 2
            if giveCandies(amount):
                res = amount
                low = amount + 1
            else:
                high = amount

        return res