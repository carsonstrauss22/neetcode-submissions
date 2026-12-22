class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        import heapq
        max_heap = [-num for num in stones]
        heapq.heapify(max_heap)

        while len(max_heap) > 1:
            y = -heapq.heappop(max_heap)
            x = -heapq.heappop(max_heap)

            if y > x:
                heapq.heappush(max_heap, -(y-x))

        if len(max_heap) == 0:
            return 0

        return -heapq.heappop(max_heap)


        


        

        