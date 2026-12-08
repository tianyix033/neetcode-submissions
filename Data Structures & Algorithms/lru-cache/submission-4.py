class Node:
    def __init__(self, data=None, key=None):
        self.val = data
        self.key = key
        self.prev = None
        self.next = None

class LinkedList:
    def __init__(self):
        self.header = Node()
        self.trailer = Node()
        self.header.next = self.trailer
        self.trailer.prev = self.header

    def move_to_end(self, node):
        self.pop_node(node)
        self.insert_at_end(node)

    def insert_at_end(self, node):
        node.next = self.trailer
        node.prev = self.trailer.prev
        self.trailer.prev.next = node
        self.trailer.prev = node

    def pop_head(self):
        if not self.header.next.next:
            raise IndexError("Pop from empty list.")
        return self.pop_node(self.header.next)
        

    def pop_node(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        return node

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.data = {}
        self.linked_list = LinkedList()

    def get(self, key: int) -> int:
        if key in self.data:
            node = self.data[key]
            self.linked_list.move_to_end(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.data:
            self.linked_list.pop_node(self.data[key])
        self.data[key] = Node(value, key)
        self.linked_list.insert_at_end(self.data[key])
        if len(self.data) > self.capacity:
            node = self.linked_list.pop_head()
            self.data.pop(node.key)

            

        
