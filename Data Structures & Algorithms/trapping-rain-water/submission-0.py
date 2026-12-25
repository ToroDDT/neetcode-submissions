class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        maxLeft = 0
        maxRight = 0
        total = 0
        while l <= r:
            if height[l] <= height[r]:
                amount = maxLeft - height[l]
                if amount < 0: 
                    total += 0 
                else:
                    total += amount
                maxLeft = max(maxLeft, height[l])
                l += 1
            else:
                amount = maxRight - height[r]
                if amount < 0:
                    total += 0
                else:
                    total += amount
                maxRight = max(maxRight, height[r])
                r -= 1
        return total