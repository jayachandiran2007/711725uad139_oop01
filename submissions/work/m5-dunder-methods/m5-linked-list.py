class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new = Node(value)
        if self.head is None:
            self.head = new
            return
        node = self.head
        while node.next is not None:
            node = node.next
        node.next = new

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node.value
            node = node.next

    def __len__(self):
        return sum(1 for _ in self)

    def __contains__(self, target):
        return any(value == target for value in self)

    def __repr__(self):
        if self.head is None:
            return "empty"
        return " -> ".join(str(value) for value in self)


lst = LinkedList()
print(lst)
for v in [1, 2, 3]:
    lst.append(v)
print(lst)
print(len(lst), 2 in lst, 9 in lst)
print([v * 10 for v in lst])
