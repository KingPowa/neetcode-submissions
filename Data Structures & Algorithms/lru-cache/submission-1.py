class Element:

    def __init__(self, key, element):
        self.key = key
        self.data = element
        self.next_node = None
        self.prev_node = None

    def __str__(self):
        previous_key = self.prev_node.key if self.prev_node is not None else None
        next_key = self.next_node.key if self.next_node is not None else None
        return f"{previous_key} <- (Data: {self.data}) -> {next_key}"

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.recency_head, self.recency_tail = None, None 
        self.max_elements = capacity

    def __evict(self):
        # Remove least recent value
        while len(self.cache) >= self.max_elements:
            least_recent_node = self.recency_head
            del self.cache[least_recent_node.key]
            self.__remove_node(least_recent_node)

    def __remove_node(self, node):
        prev_node, next_node = node.prev_node, node.next_node
        if prev_node is None:
            self.recency_head = next_node
        else:
            prev_node.next_node = next_node
        if next_node is None:
            self.recency_tail = prev_node
        else:
            next_node.prev_node = prev_node
        node.next_node, node.prev_node = None, None

    def __update_recency(self, node):
        node.prev_node = self.recency_tail
        node.next_node = None
        if self.recency_tail is None:
            self.recency_head = node
        else:
            self.recency_tail.next_node = node
        self.recency_tail = node

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.__remove_node(node)
            self.__update_recency(node)
            return self.cache[key].data
        return -1

    def put(self, key: int, value: int) -> None:
        if self.max_elements <= 0:
            return

        node = self.cache.get(key)
        if node is None:
            self.__evict()
            node = Element(key, value)
            self.cache[key] = node
        else:
            node.data = value
            self.__remove_node(node)

        self.__update_recency(node)
        


