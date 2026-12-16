class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = []
        for i in range(len(nums)):
            pairs.append([nums[i], i])
        pairs.sort()
        l = 0
        r = len(nums) - 1
        while l < r:
            value = pairs[l][0] + pairs[r][0]
            if value == target:
                return [min(pairs[l][1], pairs[r][1]), max(pairs[l][1], pairs[r][1])]
            elif value > target:
                r -= 1
            else:
                l += 1