class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
            biggestNum = -111111
            for j in range(i + 1, len(arr)):
                biggestNum = max(arr[j], biggestNum)
            arr[i] = biggestNum
        arr[-1] = -1
        return arr