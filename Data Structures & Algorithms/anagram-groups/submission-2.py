class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # groups = {}
        # for w in strs:
        #     g_key = "".join(sorted(w))
        #     if g_key in groups:
        #         groups[g_key].append(w)
        #     else:
        #         groups[g_key] = [w]
        # return list(groups.values())

        # from collections import defaultdict
        # groups = defaultdict(list)

        # for l in strs:
        #     sorted_l = "".join(sorted(l))
        #     groups[sorted_l].append(l)

        # return list(groups.values())

        groups = {}

        for w in strs:
            s_key = "".join(sorted(w))
            groups.setdefault(s_key, []).append(w)

        return list(groups.values())

