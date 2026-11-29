
class MyStack:

    def __init__(self):
        self.a = deque()
        self.b = deque()

    def push(self, x: int) -> None:
        while len(self.a) >= 1:
            self.b.append(self.a.popleft())
        self.a.append(x)

    def pop(self) -> int:
        num = self.a.popleft()
        while self.b:
            self.a.append(self.b.popleft())
        while len(self.a) > 1:
            self.b.append(self.a.popleft())
        return num

    def top(self) -> int:
        return self.a[0]

    def empty(self) -> bool:
        return len(self.a) == 0 and len(self.b) == 0