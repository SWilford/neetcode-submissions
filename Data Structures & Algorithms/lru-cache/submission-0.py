class LRUCache:

    def __init__(self, capacity: int):
        self.map = {}
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.capacity = capacity
        self.size = 0

    def get(self, key: int) -> int:
        if key in self.map:
            toGet = self.map[key]
            self.moveToFront(toGet)
            return toGet.value
        return -1

    def put(self, key: int, value: int) -> None:
        if key not in self.map:
            toAdd = Node(key, value)
            self.addToFront(toAdd)
            self.map[key] = toAdd
            self.size += 1
            if self.size > self.capacity:
                toRemove = self.tail.prev
                self.remove(toRemove)
                del self.map[toRemove.key]
                self.size -= 1
        else:
            toChange = self.map[key]
            toChange.value = value
            self.moveToFront(toChange)
    
    def addToFront(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def moveToFront(self, node):
        self.remove(node)
        self.addToFront(node)

class Node:
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None