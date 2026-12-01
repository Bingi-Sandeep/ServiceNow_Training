#153 Minimum in Rotated Sorted Array
def findMin(nums):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left += 1
            else:
                right -= 1
        return nums[left]
print(findMin([3,4,5,1,2]))