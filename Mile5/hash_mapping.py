from entry import Entry

class HashMapping:
    def __init__(self, size=2):
        self._min_buckets = 2
        self._size = size
        self._len = 0
        self._L = [[] for i in range(size)]

    def _find_bucket(self, key):
        """returns hash for key"""
        return (hash(key) % self._size)

    def put(self, key, value):
        """puts new key value pair into hash mapping"""
        if self.__contains__(key):
            buck = self._find_bucket(key)
            for entry in self._L[buck]:
                if entry.key == key:
                    entry.value = value
            return None
        ind = self._find_bucket(key)
        buck = self._L[ind]
        a = Entry(key, value)
        buck.append(a)
        self._len += 1
        if self._len >= 2*self._size:
            self.rehash(2*self._size)

    def get(self, key):
        """returns associated value for a given key"""
        if not self.__contains__(key):
            raise KeyError("Key not found")
        buck = self._find_bucket(key)
        for entry in self._L[buck]:
            if entry.key == key:
                return entry.value

    def __contains__(self, key):
        """returns true if hash mapping contains key, false if not"""
        buck = self._find_bucket(key)
        for entry in self._L[buck]:
            if entry.key == key:
                return True
        return False
        
    def __len__(self):
        """returns length of hash mapping"""
        return self._len

    def rehash(self, new_buckets):
        """rehashes hash mapping"""
        self._size = new_buckets
        new_buck = [[] for i in range(new_buckets)]
        for bucket in self._L:
            for entry in bucket:
                ind = self._find_bucket(entry.key)
                new_buck[ind].append(entry)
        self._L = new_buck