class TimeMap:

    def __init__(self):
        self.data: dict[str, dict[int, str]] = dict()
        self.timestamps: dict[str, list[int]] = dict()

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.data:
            self.data[key] = dict()
            self.timestamps[key] = list()

        self.data[key][timestamp] = value
        self.timestamps[key].append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.data:
            return ""
        l, r = 0, len(self.timestamps[key])
        while l < r:
            m = (l + r) // 2
            if self.timestamps[key][m] <= timestamp:
                l = m + 1
            else:
                r = m
        
        if l == 0:
            return ""
        return self.data[key][self.timestamps[key][l-1]]


        

