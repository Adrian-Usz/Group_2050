from entry import Entry

class HashMapping:
    def __init__(self, size=2):
        self._min_buckets = 2
        self._size = size
        self._len = 0
        self._L = [[] for i in range(self._size)]

    def put(self, key, value):
        a = Entry(key, value)


    def get(self, key):

    def __contains__(self, key):
        buck = (hash(key) % self._size)
        
    def __len__(self):
        return self._len

    def rehash(self):