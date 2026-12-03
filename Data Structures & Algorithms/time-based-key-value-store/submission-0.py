class TimeMap:

    def __init__(self):
        self.keys = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keys:
            self.keys[key] = []
        self.keys[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        value = ""
        if key in self.keys:
            values = self.keys[key]
        else:
            values = []

        left = 0
        right = len(values) - 1
        while left <= right:
            middle = (left + right) // 2
            if values[middle][1] <= timestamp:
                value = values[middle][0]
                left = middle + 1
            else:
                right = middle - 1

        return value