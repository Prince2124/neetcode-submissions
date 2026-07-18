class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # from collections import Counter
        groups_count = {}

        for v in nums:
            if v in groups_count:
                groups_count[v] += 1
            else:
                groups_count[v] = 1
        
        groups_count= dict(sorted(groups_count.items(), key=lambda x: x[1], reverse=True))
        print(groups_count)
        keys = list(groups_count.keys())
        print(keys)
        return keys[:k]



        