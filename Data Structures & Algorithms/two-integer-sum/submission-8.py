class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashset = {}

        for i, n in enumerate(nums):
            #if n not in hashset:
            hashset[n] = i
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in hashset and i != hashset[diff]:
                return [i, hashset[diff]]

        