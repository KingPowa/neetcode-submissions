class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = dict()
        for num in nums:
            if num not in counts:
                counts[num] = 0
            counts[num] += 1

        count_array = [[] for _ in range(len(nums))]
        for num, count in counts.items():
            count_array[count-1].append(num)

        result = []
        for num in count_array[::-1]:
            result.extend(num)
            if len(result) >= k:
                return result[:k]
        
        return result[:k]



            

