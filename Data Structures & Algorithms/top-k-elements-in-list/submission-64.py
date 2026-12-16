class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}
        res = []
        topK = []
        for num in nums:
            if num not in freqMap:
                freqMap[num] = 1
            else:
                freqMap[num] += 1
        for key,value in freqMap.items():
            res.append([value, key])
        res.sort(reverse=True)
        for i in range(k):
            topK.append(res[i][1])
        return topK