class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        l = 0
        h = len(nums) - 1
        while l <= h:
            m = l + (h - l) // 2
            if m - 1 >= 0 and nums[m] < nums[m - 1]:
                h = m - 1
            elif m + 1 < len(nums) and nums[m] < nums[m + 1]:
                l = m + 1
            else:
                return m

