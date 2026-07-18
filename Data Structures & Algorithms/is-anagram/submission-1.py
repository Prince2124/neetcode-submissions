class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # s = sorted(s)
        # t = sorted(t)
        # if len(s) != len(t):
        #     return False 
        # else:
        #     for i in range(len(s)):
        #         if s[i] == t[i]:
        #             continue
        #         else:
        #             return False
        #     return True

        if sorted(s) == sorted(t):
            return True
        else:
            return False
        # return True if len(sorted(s)) == len(sorted(t)) else False
                
        