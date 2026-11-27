#217. Contains Duplicate
def containsDuplicate(nums):
        seen = {}
        for num in nums:
            if num in seen:
                return True
            seen[num] = 1
        return False
print(containsDuplicate([1,2,3,1]))

#Diff Method
def containsDuplicate(nums):
        return len(nums) != len(set(nums))
print(containsDuplicate([1,2,3,1]))
        