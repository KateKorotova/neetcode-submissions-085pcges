class TimeMap:

    def __init__(self):
        self.hash_map = defaultdict(dict)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hash_map[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        if key in self.hash_map:
            timestamps = sorted(self.hash_map[key].keys())
            l, r = 0, len(timestamps) - 1
            timestamp_prev = -1
            while l <= r:
                mid = (l+r)//2
                if timestamps[mid] > timestamp:
                    r = mid - 1
                if timestamps[mid] <= timestamp:
                    timestamp_prev = max(timestamp_prev, timestamps[mid])
                    l = mid + 1
            if timestamp_prev == -1:
                return ""
            return self.hash_map[key][timestamp_prev]
        else:
            return ""

        
