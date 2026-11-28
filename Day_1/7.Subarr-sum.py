#560 Subarray Sum Equals K
#Brute Force Method
def subarraySum(nums, k):
        count = 0
        for i in range(len(nums)):
            sum = 0
            for j in range(i, len(nums)):
                sum += nums[j]
                if sum == k:
                    count += 1
        return count
print(subarraySum([1,1,1], 2))

#Diff Method
def subarraySum(nums, k):
        d = {0:1}
        pref_sum = 0
        count = 0

        for val in nums:
            pref_sum += val
            comp = pref_sum - k
            if comp in d:
                count += d[comp]
            d[pref_sum] = d.get(pref_sum, 0) + 1
        return count
print(subarraySum([1,1,1], 2))
