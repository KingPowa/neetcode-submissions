import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = dict()
        for num in nums:
            if num not in counts:
                counts[num] = 0
            counts[num] += 1

        counts = [(-v, k) for k,v in counts.items()]
        heapq.heapify(counts)
        result = []
        for i in range(k):
            result.append(heapq.heappop(counts)[1])
        return result


            

