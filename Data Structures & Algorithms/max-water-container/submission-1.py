class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        max_area = 0
        
        while left < right:
            # Calculate the width and the height of the current container
            width = right - left
            height = min(heights[left], heights[right])
            # Calculate the area and update max_area if this area is larger
            current_area = width * height
            max_area = max(max_area, current_area)
            
            # Move the pointer pointing to the shorter line inward
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return max_area