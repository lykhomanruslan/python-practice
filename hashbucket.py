# hashbucket.py

class HashBucket:
    def __init__(self, M: int, B: int):
        self.M = M                  # total number of slots
        self.B = B                  # number of buckets
        self.bucket_size = M // B   # slots in each bucket

        self.table = [None] * M
        self.overflow = []

        self.TOMBSTONE = object()

    def hash(self, data: str):
        total = 0

        for char in data:
            total += ord(char)

        return total % self.B

    def print(self):
        result = []

        # Main hash table
        for item in self.table:
            if item is None:
                result.append("F")
            elif item is self.TOMBSTONE:
                result.append("T")
            else:
                result.append(item)

        # Overflow array
        for item in self.overflow:
            result.append(item)

        print(" ".join(result))

    def insert(self, data: str):
        # Ignore duplicates in the main table
        for item in self.table:
            if item == data:
                return

        # Ignore duplicates in overflow
        if data in self.overflow:
            return

        bucket = self.hash(data)

        # Find where this bucket starts
        start = bucket * self.bucket_size
        end = start + self.bucket_size

        first_tombstone = None

        # Search only inside the assigned bucket
        for pos in range(start, end):
            if self.table[pos] is self.TOMBSTONE:
                if first_tombstone is None:
                    first_tombstone = pos

            elif self.table[pos] is None:
                if first_tombstone is not None:
                    self.table[first_tombstone] = data
                else:
                    self.table[pos] = data
                return

        # No normal empty slot, but there was a tombstone
        if first_tombstone is not None:
            self.table[first_tombstone] = data
            return

        # Bucket is full -> overflow array
        self.overflow.append(data)

    def delete(self, data: str):
        bucket = self.hash(data)

        start = bucket * self.bucket_size
        end = start + self.bucket_size

        # Look inside its bucket
        for pos in range(start, end):
            if self.table[pos] == data:
                self.table[pos] = self.TOMBSTONE
                return

        # If not in the main table, check overflow
        if data in self.overflow:
            self.overflow.remove(data)


if __name__ == "__main__":
    table = HashBucket(8, 4)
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
