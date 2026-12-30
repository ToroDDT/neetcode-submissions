class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        potions.sort()
        res = []
        for spell in spells:
            low = 0
            high = len(potions) - 1
            while low <= high:
                mid = low + (high - low) // 2
                product = potions[mid] * spell
                if product >= success:
                    high = mid - 1
                elif product < success:
                    low = mid + 1
            res.append(len(potions) - low)
        return res