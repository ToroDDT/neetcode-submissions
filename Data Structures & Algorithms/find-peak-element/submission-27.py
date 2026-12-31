class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        low = 0
        high = len(nums) - 1
        while low <= high:
            m = low + (high - low) // 2
            if m > 0 and nums[m] < nums[m - 1]:
                high = m - 1
            elif m < len(nums) - 1 and nums[m] < nums[m + 1]:
                low = m + 1
            else:
                return m