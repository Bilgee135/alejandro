class TimeMap:

    def __init__(self):
        self.timemap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timemap:
            self.timemap[key] = []
        self.timemap[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        keyList = self.timemap.get(key, [])
        ans = ""

        L, R = 0, len(keyList) - 1
        while L <= R:
            mid = (L + R) // 2
            
            if keyList[mid][1] <= timestamp:
                ans = keyList[mid][0]
                L = mid + 1
            else:
                R = mid - 1
        
        return ans