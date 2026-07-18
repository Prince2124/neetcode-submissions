class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}
        for w in strs:
            w_key = "".join(sorted(w))
            if w_key in group:
                group[w_key].append(w)
            else:
                group[w_key] = [w]
        return list(group.values())