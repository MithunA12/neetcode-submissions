import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        
        minHeap = []
        for num, fr in freq.items():
            heapq.heappush(minHeap, (-fr, num))
        
        ret = []
        i = 0
        while minHeap and i < k:
            fr, num = heapq.heappop(minHeap)
            ret.append(num)
            i += 1
        
        return ret