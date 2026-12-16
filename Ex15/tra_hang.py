"""Hàng đợi phiếu trả hàng của Tiki."""

from collections import deque


class TwoStackQueue:
    def __init__(self):
        self._in = []
        self._out = []

    def _shift(self):
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())

    def enqueue(self, ticket):
        self._in.append(ticket)

    def dequeue(self):
        self._shift()
        if not self._out:
            raise IndexError("hàng đợi rỗng")
        return self._out.pop()

    def peek(self):
        self._shift()
        if not self._out:
            raise IndexError("hàng đợi rỗng")
        return self._out[-1]

    def size(self):
        return len(self._in) + len(self._out)


class DequeQueue:
    def __init__(self):
        self._data = deque()

    def enqueue(self, ticket):
        self._data.append(ticket)

    def dequeue(self):
        if not self._data:
            raise IndexError("hàng đợi rỗng")
        return self._data.popleft()

    def peek(self):
        if not self._data:
            raise IndexError("hàng đợi rỗng")
        return self._data[0]

    def size(self):
        return len(self._data)


if __name__ == "__main__":
    q = TwoStackQueue()
    for t in ("TH01", "TH02", "TH03"):
        q.enqueue(t)
    print("Xử lý:", q.dequeue(), q.dequeue())
    print("Đầu hàng:", q.peek())
    print("Xử lý:", q.dequeue())