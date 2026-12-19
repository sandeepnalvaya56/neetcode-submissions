from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # min heap -> carries a tuple of (frequency, number)
        # we push elements one by one into the heap
        # after pushing an element, heap will keep the minimum frequency number on top
        # so if our length breaches k, then we can pop the minimum frequency number 
        if not nums:
            return None
        freqMap = Counter(nums)
        minHeap = []
        for key, value in freqMap.items():
            heapq.heappush(minHeap, (value,key))
            if len(minHeap) > k:
                heapq.heappop(minHeap)
        result = []
        for pair in minHeap:
            result.append(pair[1])
        return result