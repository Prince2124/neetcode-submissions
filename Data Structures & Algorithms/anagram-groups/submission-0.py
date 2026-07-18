class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for w in strs:
            g_key = "".join(sorted(w))
            if g_key in groups:
                groups[g_key].append(w)
            else:
                groups[g_key] = [w]
        return list(groups.values())