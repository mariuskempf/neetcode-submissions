class Node:
    def __init__(self, key: int, value: int):
        # Node in a doubly-linked-list
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):

        self.hashmap = {}
        # { 'key': 'Node' }

        self.capacity = capacity

        # Set up emtpy doubly linked list
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)

        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        
        if key not in self.hashmap:
            return -1
        
        # return existing 
        if key in self.hashmap:
            # move node to tail
            node = self.hashmap[key]
            self.remove_node(node)
            self.put_to_tail(node)

            # return it's value
            return node.value
        

    def put(self, key: int, value: int) -> None:
        
        if key in self.hashmap:
            #...
            node = self.hashmap[key]
            # remove from linkedlist
            self.remove_node(node)
            
            node.value = value
            
            # update hashmap entry
            self.hashmap[key] = node
            # add new one to linkedlist
            self.put_to_tail(node)
        
        else:
            node = Node(key, value)
            # add to hashmap
            self.hashmap[key] = node
            # add to tail of linkedlist
            self.put_to_tail(node)

            # check capacity
            if len(self.hashmap) > self.capacity:
                # remove least used from hashmap
                del self.hashmap[self.head.next.key]
                # remove least used from linkedlist
                self.remove_node(self.head.next)
                


    def remove_node(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def put_to_tail(self, node: Node) -> None:
        node.prev = self.tail.prev
        node.next = self.tail

        self.tail.prev.next = node
        self.tail.prev = node
