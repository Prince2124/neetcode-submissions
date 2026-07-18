class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # num_set = set(nums)
        # if len(num_set) == len(nums):
        #     return False
        # else:
        #     return True 
        nums.sort()

        for i in range(1, len(nums)):
            if nums[i] == nums[i-1]:
                return True
        return False 

        