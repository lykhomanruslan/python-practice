class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def print(self):
        current = self.head

        while current is not None:
            print(current.data, end="")

            if current.next is not None:
                print(" -> ", end="")

            current = current.next

        print()

    def append(self, data):
        new_node = Node(data)

        # Empty list
        if self.head is None:
            self.head = new_node
            return

        # Find the last node
        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def insert(self, data, i):
        if i < 0:
            raise IndexError("Invalid index")

        new_node = Node(data)

        # Insert at beginning
        if i == 0:
            new_node.next = self.head
            self.head = new_node
            return

        current = self.head

        # Find node before position i
        for _ in range(i - 1):
            if current is None:
                raise IndexError("Index out of range")
            current = current.next

        if current is None:
            raise IndexError("Index out of range")

        new_node.next = current.next
        current.next = new_node

    def delete(self, i):
    # Invalid index or empty list
        if i < 0 or self.head is None:
            return None

        # Delete first node
        if i == 0:
            deleted_data = self.head.data
            self.head = self.head.next
            return deleted_data

        current = self.head

        # Move to the node before index i
        for _ in range(i - 1):
            if current.next is None:
                return None
            current = current.next

        # Index is outside the list
        if current.next is None:
            return None

        deleted_data = current.next.data
        current.next = current.next.next

        return deleted_data


if __name__ == "__main__":
    L = LinkedList()

    L.append(1)
    L.append(3)
    L.print()

    L.insert(10, 1)
    L.insert(15, 0)
    L.print()

    L.delete(0)
    L.print()
