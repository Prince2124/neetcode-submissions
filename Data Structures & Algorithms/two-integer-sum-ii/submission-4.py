class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # set_list = numbers
        # set_list = sorted(list(set_list))
        map_set = {}
        for i, n in enumerate(numbers):
            if n not in map_set:
                map_set[n] = i
               
        for n, i in map_set.items():
            if (target-n) in map_set:
                if i < map_set[target-n]:
                    return [1+i, 1+map_set[target-n]]
