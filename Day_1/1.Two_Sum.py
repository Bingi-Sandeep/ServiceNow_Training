#1. Two Sum
def twoSum(nums, target):
        seen = {}
        for idx in range(len(nums)):
            req = target - nums[idx]
            if req in seen:
                return [idx, seen[req]]
            seen[nums[idx]] = idx
print(twoSum([2,7,11,15], 9))