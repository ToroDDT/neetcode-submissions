class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        sequence = set()
        for num in nums:
            sequence.add(num)
        for num in nums:
            check = num - 1
            if check not in sequence:
                new = 1
                value = num + 1
                while value in sequence:
                    new += 1
                    value += 1
                res = max(new, res)
        return res