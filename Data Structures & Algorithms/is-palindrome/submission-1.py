class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        ss2 = ''
        for c in s:
            if c.isalpha() or c.isalnum():
                ss2 += c 
        print(ss2)
        if ss2 == ss2[::-1]:
            return True
        else:
            return False
