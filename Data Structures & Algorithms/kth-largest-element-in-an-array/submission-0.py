class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        import heapq

        min_heap = nums[:k]
        heapq.heapify(min_heap)

        for num in range(k, len(nums)):
            if nums[num] > min_heap[0]:
                heapq.heapreplace(min_heap, nums[num])

        return min_heap[0]
        
        