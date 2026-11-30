#15 - 3 Sum
#Brute Force Method
def threeSum(nums):
        res = []
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    if (i != j and i != k and j != k) and nums[i] + nums[j] + nums[k] == 0:
                        triplet = sorted([nums[i], nums[j], nums[k]])
                        if triplet not in res:
                            res.append(triplet)
        return res
print(threeSum([-1,0,1,2,-1,-4]))

#Diff Method
def threeSum(nums):
        nums.sort()
        res = []
        n = len(nums)
        for fixed in range(n - 2):

            if fixed > 0 and nums[fixed] == nums[fixed - 1]:
                continue

            left = fixed + 1
            right = n - 1
            while left < right:
                curr_tot = nums[fixed] + nums[left] + nums[right]

                if curr_tot == 0:
                    res.append([nums[fixed], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -=  1
                elif curr_tot < 0:
                    left += 1
                else:
                    right -= 1
        return res
print(threeSum([-1,0,1,2,-1,-4]))