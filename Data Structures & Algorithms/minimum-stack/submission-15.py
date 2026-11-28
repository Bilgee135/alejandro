class MinStack:

    def __init__(self):
        self.stack = []
        self.track = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.track:
            self.track.append(min(self.track[-1], val))
        else:
            self.track.append(val)
            
    def pop(self) -> None:
        self.stack.pop()
        self.track.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.track[-1]
        
