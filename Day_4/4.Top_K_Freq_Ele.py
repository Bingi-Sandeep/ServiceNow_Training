#347 Top K Frequent Elements
'''
Input
nums =[4,1,-1,2,-1,2,3]
k = 2
Stdout = [2, -1, 1, 3, 4] - list of elements sorted by frequency in descending order
Output = [2,-1]
'''
def topKFrequent(nums, k):
        freq = {}
        for i in nums:
            freq[i] = freq.get(i, 0) + 1
        res = sorted(freq, key = freq.get, reverse= True)
        return res[:k]
print(topKFrequent([1,1,1,2,2,3], 2))