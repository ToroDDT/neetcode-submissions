class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        low = 0
        high = len(nums) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if ((mid - 1 < 0 or nums[mid] != nums[mid - 1])) and ((mid + 1 == len(nums) or nums[mid] != nums[mid + 1])):
                return nums[mid]
            leftSize = mid - 1 if nums[mid] == nums[mid - 1] else mid
            if leftSize % 2:
                high = mid - 1
            else:
                low = mid + 1
