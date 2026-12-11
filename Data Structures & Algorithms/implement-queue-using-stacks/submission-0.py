class MyQueue:

    def __init__(self):
        self.inbox = []
        self.outbox = []

    def push(self, x: int) -> None:
        self.inbox.append(x)

    def pop(self) -> int:
        if not self.outbox:
            for _ in range(len(self.inbox)):
                self.outbox.append(self.inbox.pop())
        return self.outbox.pop()

    def peek(self) -> int:
        if self.outbox:
            return self.outbox[-1]
        return self.inbox[0]

    def empty(self) -> bool:
        if not self.inbox and not self.outbox:
            return True
        return False
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()