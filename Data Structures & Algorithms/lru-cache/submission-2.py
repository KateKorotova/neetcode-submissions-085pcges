class Node:
    def __init__(self, key=0, val=0, prev=None, next=None):
        self.key = key
        self.val = val 
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity 
        self.hashmap = defaultdict(Node)
        self.left, self.right = Node(), Node()
        self.left.next = self.right
        self.right.prev = self.left
        
    def insert(self, node):
        last_node = self.right.prev
        last_node.next = node
        node.prev = last_node
        node.next = self.right
        self.right.prev = node

    def remove(self, node):
        node.next.prev, node.prev.next = node.prev, node.next

    def get(self, key: int) -> int:
        if key in self.hashmap:
            self.remove(self.hashmap[key])
            self.insert(self.hashmap[key])
            return self.hashmap[key].val
        return -1
        
    def put(self, key: int, value: int) -> None:
        if key in self.hashmap:
            self.remove(self.hashmap[key])
        node = Node(key, value)
        self.hashmap[key] = node
        self.insert(node)
        if len(self.hashmap) > self.capacity:
            del_node = self.left.next 
            self.remove(del_node)
            del self.hashmap[del_node.key]






        
