class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}
        answer = []

        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        buckets = []

        for i in range(len(nums) + 1):
            buckets.append([])

        for num, frequency in count.items():
            buckets[frequency].append(num)

        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                answer.append(num)
                if len(answer) == k:
                    return answer


        