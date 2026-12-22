class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for n in nums:
            count[n] = 1 + count.get(n, 0)
        freq = sorted(count, key=count.get, reverse = True)
        return freq[:k]
        
            
