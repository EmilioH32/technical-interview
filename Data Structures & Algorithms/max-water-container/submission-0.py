class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        max = 0

        while left < right:
            width = right - left
            height = min(heights[left], heights[right])
            area = width * height

            if area > max:
                max = area
            
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return max