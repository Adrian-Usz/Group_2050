class PriorityEntry:
    def __init__(self, item, priority):
        self.priority = priority
        self.item = item
    def __lt__(self, other):
        return self.priority < other.priority
    
class HeapPriorityQueue:
    def __init__(self):
        self._entries = []
    def _parent(self, i):
        return (i - 1) // 2
    def _children(self, i):
        left = (2 * i) + 1
        right = (2 * i) + 2
        return range(left, min(len(self._entries), right + 1))
    def _swap(self, a, b):
        self._entries[a], self._entries[b] = self._entries[b], self._entries[a]
    def _upheap(self, i):
        parent = self._parent(i)
        if i > 0 and self._entries[i] < self._entries[parent]:
            self._swap(i, parent)
            self._upheap(parent)
    def _downheap(self, i):
        children = self._children(i)
        if children:
            child = children[0]
            for c in children:
                if self._entries[c] < self._entries[child]:
                    child = c
            if self._entries[child] < self._entries[i]:
                self._swap(i, child)
                self._downheap(child)
    def insert(self, item, priority):
        self._entries.append(PriorityEntry(item, priority))
        self._upheap(len(self._entries) - 1)
    def find_min(self):
        if self.is_empty:
            return None
        return self._entries[0].item
    def remove_min(self):
        if self.is_empty:
            return None
        item = self._entries[0].item
        self._entries[0] = self._entries[-1]
        self._entries.pop()
        self._downheap(0)
        return item
    def __len__(self):
        return len(self._entries)
    def is_empty(self):
        if len(self) == 0:
            return True
        return False