class MinStack:
    stack = []
    track = []
    m = 2147483647 +1
    def __init__(self):
        self.stack = []
        self.track = []
        self.m = 2147483647 +1

    def push(self, val: int) -> None:
        self.m = min(val, self.m)
        self.stack.append(val)
        self.track.append(self.m)
        

    def pop(self) -> None:
        self.stack.pop()
        self.track.pop()
        if len(self.track) > 0:
            self.m = self.track[-1]
        else:
            self.m = 2147483647 +1

    def top(self) -> int:
        top = self.stack[-1]
        return top

    def getMin(self) -> int:
        top = self.track[-1]
        return top
