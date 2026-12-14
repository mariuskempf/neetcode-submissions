class Node:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    # Doubly Linked List with HashMap
    # Tail has the Most Recent Used

    def __init__(self, capacity: int):
        
        # use hashmap for 0(1) access
        self.hashmap = {}

        # initialize empty Linked List
        self.tail = Node(-1, -1)    
        self.head = Node(-1, -1)
        self.tail.prev = self.head
        self.head.next = self.tail

        self.capacity = capacity
        

    def get(self, key: int) -> int:
        if key not in self.hashmap:
            return -1

        self._remove_node(self.hashmap[key])
        self._add_node_to_tail(self.hashmap[key])
        
        return self.hashmap[key].value
        

    def put(self, key: int, value: int) -> None:
        # First remove existing
        if key in self.hashmap:
            self._remove_node(self.hashmap[key])
        
        # Create Node and add to hashmap
        node = Node(key, value)
        self.hashmap[key] = node

        # Check capacity first (to avoid list overflow)
        if len(self.hashmap) > self.capacity:
            # remove last recently used (lru) node
            lru_node = self.head.next
            self._remove_node(lru_node)
            del self.hashmap[lru_node.key]

        # if len(hashmap.keys) > self.capacity:

        # Add new node to linked list
        self._add_node_to_tail(node)

    def _remove_node(self, node: Node) -> None:
        # New references to skip given node
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def _add_node_to_tail(self, node: Node) -> None:
        # Adds element between tail and latest entry
        self.tail.prev.next = node
        node.prev = self.tail.prev
        self.tail.prev = node
        node.next = self.tail


        
