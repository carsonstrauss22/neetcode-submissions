class TimeMap:

    def __init__(self):
        self.time_map = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.time_map:
            self.time_map[key] = []

        self.time_map[key].append((timestamp, value))


    def get(self, key: str, timestamp: int) -> str:
        if key not in self.time_map:
            return ""

        entries = self.time_map[key]
        left = 0
        right = len(entries) - 1
        answer = ""

        while left <= right:
            mid = (left + right) // 2
            if entries[mid][0] <= timestamp:
                answer = entries[mid][1]
                left = mid + 1
            else:
                right = mid - 1

        return answer         
        
