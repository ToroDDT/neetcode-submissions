class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        low, high = max(weights), sum(weights)
        res = high
        def canShip(capacity):
            ships, curCap = 1, capacity
            for weight in weights:
                if curCap - weight < 0:
                    ships += 1
                    if ships > days:
                        return False
                    curCap = capacity
                curCap -= weight
            return True
        while low < high:
            mid = low + (high - low) // 2
            if canShip(mid):
                res = min(res, mid)
                high = mid
            else:
                low = mid + 1
        return res
        