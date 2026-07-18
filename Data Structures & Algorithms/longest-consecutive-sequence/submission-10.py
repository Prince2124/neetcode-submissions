class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums) # Removes duplicates and allows O(1) lookups
        longest = 0

        for num in num_set:
            # Check if 'num' is the START of a sequence
            # If (num - 1) is in the set, 'num' is NOT the start
            if (num - 1) not in num_set:
                current_streak = 1

                # Keep counting the next numbers in the sequence
                while (num + current_streak) in num_set:
                    current_streak += 1

                longest = max(longest, current_streak)

        return longest