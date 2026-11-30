#11 Container With Most Water
def maxArea(height):
        left, right = 0, len(height) - 1
        max_water = 0
        while left < right:
            curr_hgt = min(height[left], height[right]) * (right - left)
            max_water = max(max_water, curr_hgt)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return max_water
print(maxArea([1,8,6,2,5,4,8,3,7]))