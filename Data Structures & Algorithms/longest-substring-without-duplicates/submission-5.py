class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        left = 0
        last_seen = {} # Stores the last index of each character

        for right, char in enumerate(s):
            # If char is in map and within current window, jump left pointer
            if char in last_seen and last_seen[char] >= left:
                left = last_seen[char] + 1
            
            # Update current max length
            max_length = max(max_length, right - left + 1)
            # Record/update the position of the character
            last_seen[char] = right
            
        return max_length
