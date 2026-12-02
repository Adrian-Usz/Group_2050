class BSTNode:
    def __init__(self, key, value):
        '''initializes bst node'''
        self.key = key
        self.value = list(value) if isinstance(value, list) else [value]
        self.left = None
        self.right = None
        self.weight = 1
    def get(self, key):
        ''''returns node for given key'''
        if self.key == key:
            return self
        if self.key > key:
            if self.left is not None:
                return self.left.get(key)
        if self.key < key:
            if self.right is not None:
                return self.right.get(key)
        raise KeyError("key not in tree")
    def put(self, key, value, parent = None):
        '''adds node to tree for given key'''
        if self.key == key:
            if isinstance(value, list):
                self.value.extend(value)
            else:
                self.value.append(value)
        elif self.key > key:
            if self.left is not None:
                self.left.put(key, value, parent = self)
            else:
                self.left = BSTNode(key, value)
        elif self.key < key:
            if self.right is not None:
                self.right.put(key, value, parent = self)
            else:
                self.right = BSTNode(key, value)
        left_w, right_w = self.update_weight()
        if (max(left_w, right_w) + 1) / (min(left_w, right_w) + 1) >= 4:
            if left_w > right_w:
                return self.rotate_right(parent)
            else:
                return self.rotate_left(parent)
        return self
    def update_weight(self):
        '''updates weights'''
        left_w = self.left.weight if self.left is not None else 0
        right_w = self.right.weight if self.right is not None else 0
        self.weight = left_w + right_w + 1
        return left_w, right_w
    def floor(self, key):
        '''returns floor of node'''
        if self.key == key:
            return self
        elif self.key > key:
            if self.left is not None:
                return self.left.floor(key)
            else:
                return None
        elif self.key < key:
            if self.right is not None:
                floor = self.right.floor(key)
                return floor if floor is not None else self
            else:
                return self
    def ceil(self, key):
        '''returns ceil of node'''
        if self.key == key:
            return self
        elif self.key < key:
            if self.right is not None:
                return self.right.ceil(key)
            else:
                return None
        elif self.key > key:
            if self.left is not None:
                ceil = self.left.ceil(key)
                return ceil if ceil is not None else self
            else:
                return self
    def _swapwith(self, other):
        '''swaps two nodes'''
        self.key, other.key = other.key, self.key
        self.value, other.value = other.value, self.value
    def maxnode(self):
        '''returns max node at or below given node'''
        return self.right.maxnode() if self.right else self
    def remove(self, key):
        '''removes node from tree'''
        if key == self.key:
            if self.left is None:
                return self.right
            if self.right is None:
                return self.left
            self._swapwith(self.left.maxnode())
            self.left = self.left.remove(key)
        elif key < self.key and self.left:
            self.left = self.left.remove(key)
        elif key > self.key and self.right:
            self.right = self.right.remove(key)
        else:
            raise KeyError("key not found")
        return self    
    def rotate_left(self, parent):
        '''rotates tree left'''
        old, new = self, self.right
        old.right = new.left
        new.left = old
        old.update_weight()
        new.update_weight()
        if parent is not None:
            left_child = self.key < parent.key
            if left_child:
                parent.left = new
            else:
                parent.right = new
        return new
    def rotate_right(self, parent):
        '''rotates tree right'''
        old, new = self, self.left
        old.left = new.right
        new.right = old
        old.update_weight()
        new.update_weight()
        if parent is not None:
            left_child = self.key < parent.key
            if left_child:
                parent.left = new
            else:
                parent.right = new
        return new