class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l , r = 0, len(heights)-1
        max_area = 0
        for i in range(len(heights)):
            h = min(heights[l], heights[r])
            curr_area = (r-l)*h
            
            if heights[l] < heights[r]:
                l +=1
            else:
                r -= 1
            max_area = max(max_area, curr_area)
        return max_area