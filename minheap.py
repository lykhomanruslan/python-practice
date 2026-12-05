
class MinHeap:
    def __init__(self, A: list):
        self.heap = A.copy()
        for i in range(len(self.heap) // 2 - 1, -1, -1):
            self._sift_down(i)

    def _sift_down(self, i):
        n = len(self.heap)
        while 2 * i + 1 < n:
            left = 2 * i + 1
            right = 2 * i + 2
            smallest = left

            if right < n and self.heap[right] < self.heap[left]:
                smallest = right

            if self.heap[i] <= self.heap[smallest]:
                break

            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            i = smallest

    def print(self):
        print(' '.join(map(str, self.heap)))

    def push(self, key: int):
        self.heap.append(key)
        i = len(self.heap) - 1

        while i > 0:
            parent = (i - 1) // 2
            if self.heap[parent] <= self.heap[i]:
                break

            self.heap[parent], self.heap[i] = self.heap[i], self.heap[parent]
            i = parent

    def pop(self):
        if not self.heap:
            raise IndexError('pop from empty heap')

        minimum = self.heap[0]
        last = self.heap.pop()

        if self.heap:
            self.heap[0] = last
            self._sift_down(0)

        return minimum


if __name__ == '__main__':
    heap = MinHeap([4, 8, 6, 5, 1, 2, 3])
    heap.print()
    print(heap.pop())
    heap.push(9)
    heap.print()
