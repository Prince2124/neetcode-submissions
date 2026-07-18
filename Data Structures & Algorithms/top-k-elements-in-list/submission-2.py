class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # from collections import Counter
        # groups_count = {}
        # for v in nums:
        #     if v in groups_count:
        #         groups_count[v] += 1
        #     else:
        #         groups_count[v] = 1
        # groups_count = dict(sorted(groups_count.items(), key= lambda x:x[1], reverse=True))
        # keys = list(groups_count.keys())
        # return keys[:k]

        count = {}
        for n in nums:
            count[n] = 1 + count.get(n,0)
        buckts = [[] for i in range(len(nums)+ 1)]
        for n,c in count.items():
                buckts[c].append(n)
        res = []
        for i in range(len(buckts)-1,0,-1):
            for n in buckts[i]:
                res.append(n)
                if len(res) == k:
                    return res
            



        