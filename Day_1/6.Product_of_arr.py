#238 Product of Array Except Self
#Brute Force Approach
def productExceptSelf(self, nums):
        res = []
        prod = 1
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i != j:
                    prod = prod * nums[j]
            res.append(prod)
            prod = 1
print(productExceptSelf([1,2,3,4]))

#Diff Method
