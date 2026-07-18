class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)== 0:
            return 0
        
        nums = list(set(nums))
        nums.sort()
        print(nums)
        lc = nums[0]
        l = 1
        re = l
        for i in range(1, len(nums)):
            if lc+1 == nums[i]:
                l += 1
                lc = nums[i]
                re = max(re, l)
            else:
                lc = nums[i]
                l = 1
                
        return re