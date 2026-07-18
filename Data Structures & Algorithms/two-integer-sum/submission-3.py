class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # tem_dict = {}
        # for i,v in enumerate(nums):
        #     tem_dict[v] = i
        # nums.sort()
        # l = 0
        # r = len(nums)-1
        # for i in range(len(nums)):
        #     curr_sum = nums[l] + nums[r]
        #     if curr_sum == target:
        #         return [tem_dict[nums[l]], tem_dict[nums[r]]]
        #     elif curr_sum > target:
        #         r -= 1
        #     elif curr_sum < target:
        #         l += 1


        indices = {}  # val -> index

        for i, n in enumerate(nums):
            indices[n] = i

        for i, n in enumerate(nums):
            diff = target - n
            if diff in indices and indices[diff] != i:
                return [i, indices[diff]]
        return []
        # for i in range(len(nums)):
        #     rem = target- nums[i]
        #     for j in range(i+1, len(nums)):
        #         if rem == nums[j]:
        #             return [i,j]
        