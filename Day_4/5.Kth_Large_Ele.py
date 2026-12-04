#215 Kth Largest Element in an Array
import heapq
def findKthLargest(nums, k):
        heap = []
        
        for x in nums:
            heapq.heappush(heap, x)

            if len(heap) > k:
                heapq.heappop(heap)
                
        return heap[0]
print(findKthLargest([3,2,1,5,6,4], 2))