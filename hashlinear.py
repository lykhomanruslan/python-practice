# hashlinear.py

class HashLinear:
    def __init__(self, M: int):
        self.M = M
        self.table = [None] * M
        self.TOMBSTONE = object()

    def hash(self, data: str):
        total = 0

        for char in data:
            total += ord(char)

        return total % self.M

    def print(self):
        result = []

        for item in self.table:
            if item is None:
                result.append("F")
            elif item is self.TOMBSTONE:
                result.append("T")
            else:
                result.append(item)

        print(" ".join(result))

    def insert(self, data: str):
        index = self.hash(data)
        first_tombstone = None

        # Probe at most M slots
        for i in range(self.M):
            pos = (index + i) % self.M

            # Duplicate -> do nothing
            if self.table[pos] == data:
                return

            # Remember first deleted slot
            if self.table[pos] is self.TOMBSTONE:
                if first_tombstone is None:
                    first_tombstone = pos

            # Empty slot -> insert
            elif self.table[pos] is None:
                if first_tombstone is not None:
                    self.table[first_tombstone] = data
                else:
                    self.table[pos] = data
                return

        # Table contained no empty slots, but we may have found a tombstone
        if first_tombstone is not None:
            self.table[first_tombstone] = data

    def delete(self, data: str):
        index = self.hash(data)

        for i in range(self.M):
            pos = (index + i) % self.M

            # Empty slot means the item cannot be farther in the probe sequence
            if self.table[pos] is None:
                return

            if self.table[pos] == data:
                self.table[pos] = self.TOMBSTONE
                return


if __name__ == "__main__":
    table = HashLinear(8)
    table.print()

    table.insert("apple")
    table.insert("orange")
    table.insert("banana")
    table.insert("grapes")
    table.insert("mango")
    table.insert("peach")
    table.insert("apple")
    table.print()

    table.delete("banana")
    table.delete("kiwi")
    table.delete("peach")
    table.print()
