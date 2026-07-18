class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        set_list = set(numbers)
        set_list = sorted(list(set_list))
        map_set = {}
        for i, n in enumerate(set_list):
            if n not in map_set:
                map_set[n] = i
        print(map_set)       
        for n, i in map_set.items():
            if (target-n) in map_set:
                return [1+i, 1+map_set[target-n]]
