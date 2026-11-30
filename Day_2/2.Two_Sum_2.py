#167 Two Sum II - Input Array Is Sorted
#Index starts from 1
#Two Pointer Approach
def twoSum(numbers, target):
        left = 0
        right = len(numbers) - 1

        while left < right:
            if target == numbers[left] + numbers[right]:
                return [left + 1, right + 1]
            if numbers[left] + numbers[right] > target:
                right -= 1
            else:
                left += 1
print(twoSum([2,7,11,15], 9))