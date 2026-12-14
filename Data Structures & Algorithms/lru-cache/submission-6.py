class Node:
    def __init__(self, key: int, value: int):
        self.next = None
        self.prev = None
        
        self.key = key
        self.value = value

class LRUCache:

    def __init__(self, capacity: int):

        self.hashmap = {}
        
        self.tail = Node(-1, -1)
        self.head = Node(-1, -1)

        self.tail.prev = self.head
        self.head.next = self.tail

        self.capacity = capacity        

    def get(self, key: int) -> int:
        # check if available
        if key not in self.hashmap:
            return -1

        # move node to tail (using existing entry/node)
        self._remove_node(self.hashmap[key])
        self._add_node_to_tail(self.hashmap[key])
        
        # return value
        return self.hashmap[key].value

    def put(self, key: int, value: int) -> None:
        # remove existing
        if key in self.hashmap:
            self._remove_node(node=self.hashmap[key])
        
        # Create new node and add it to the tail
        node = Node(key, value)
        self.hashmap[key] = node

        # First remove an element if needed
        if len(self.hashmap) > self.capacity:
            del self.hashmap[self.head.next.key]
            self._remove_node(node=self.head.next)

        # Finally add new node to hashmap
        self._add_node_to_tail(node)
        
    def _remove_node_from_head(self, node: Node):
        # this must be generic!
        # we also need to remove a node when we set it to the front!
        self.head.next = node.next
        node.next.prev = self.head

    def _remove_node(self, node: Node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_node_to_tail(self, node: Node):
        # ...
        prev_node = self.tail.prev

        node.prev = prev_node
        node.next = self.tail

        prev_node.next = node
        self.tail.prev = node
