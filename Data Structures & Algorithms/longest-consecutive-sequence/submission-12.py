class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        lon = 0
        for n in num_set:
            curr_streak = 0
            if n-1 not in num_set:
                curr_streak = 1
                while n+ curr_streak in num_set:
                    curr_streak += 1
                    #n += 1
            lon = max(lon, curr_streak)
        return lon