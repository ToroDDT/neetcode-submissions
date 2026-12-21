class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        biggestNum = arr[-1]
        for i in range(len(arr) - 2, -1, -1):
            tmp = arr[i]
            arr[i] = max(biggestNum, arr[i + 1])
            biggestNum = max(biggestNum, tmp)
        arr[-1] = -1
        return arr