class TimeMap:

    def __init__(self):
        self.storedkeys = {}

    def __findprev(self, key, timestamp):
        timestamps = list(self.storedkeys[key].keys())
        start, end = 0, len(timestamps) - 1
        if timestamps[start] > timestamp: return ""
        while end > start:
            middle = (end - start + 1) // 2 + start
            if timestamps[middle] > timestamp:
                end = middle - 1
            else:
                start = middle
        return self.storedkeys[key][timestamps[end]]

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.storedkeys:
            self.storedkeys[key] = {}
        self.storedkeys[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.storedkeys: 
            return ""
        if timestamp in self.storedkeys[key]: 
            return self.storedkeys[key][timestamp]
        return self.__findprev(key, timestamp)
