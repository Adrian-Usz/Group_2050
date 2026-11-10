def recursive_total_price(products) -> float:
    """calculates total price of products recursively"""
    if products == []:
        return 0.0
    return products[-1].price + recursive_total_price(products[:-1])

def fewest_coins(coins, amount, memo = None):
    result = _fewest_coins(coins, amount, memo)
    if result == float('inf'):
        return -1
    else:
        return result

def _fewest_coins(coins, amount, memo = None) -> int:
    """finds fewest coins to return change"""
    if memo is None:
        memo = {}
    if amount == 0:
        return 0
    if amount < 0:
        return float('inf')
    if amount in memo:
        return memo[amount]
    best = float('inf')
    for coin in coins:
        best = min(best, 1 + _fewest_coins(coins, amount - coin, memo))
    memo[amount] = best
    return best

def bubble_sort(products) -> None:
    """bubble sorts product list"""
    for j in range(len(products) - 1):
            for i in range(len(products) - 1 - j):
                if products[i].get_id() > products[i+1].get_id():
                    products[i], products[i+1] = products[i+1], products[i]

def selection_sort(products) -> None:
    """selection sorts product list"""
    n = len(products)
    for i in range(n-1):
        index_of_max = 0
        for index in range(n-i):
            if products[index].get_id() > products[index_of_max].get_id():
                index_of_max = index
        products[n - i - 1], products[index_of_max] = products[index_of_max], products[n - i -1]

def insertion_sort(products) -> None:
    """"insertion sorts product list"""
    n = len(products)
    for i in range(n):
        j = n - i - 1
        while j < n - 1 and (products[j].get_id() > products[j+1].get_id()):
            products[j], products[j+1] = products[j+1], products[j]
            j += 1

def binary_search(products, product_id, left=0, right=None) -> int:
    """Performs binary search and returns index"""
    if right is None:
        right = len(products) - 1
    if right < left:
        return -1
    median = (left + right) // 2
    if product_id == products[median].get_id():
        return median
    elif product_id < products[median].get_id():
        return binary_search(products, product_id, left, median - 1)
    else:
        return binary_search(products, product_id, median + 1, right)

def store_binary_search(products, product_id) -> int:
    """"performs binary search on product list and returns product"""
    if len(products) == 0:
        return None
    median = len(products) // 2
    if product_id == products[median].get_id():
        return products[median]
    elif product_id < products[median].get_id():
        return store_binary_search(products[:median], product_id)
    elif product_id > products[median].get_id():
        return store_binary_search(products[median + 1:], product_id)

def merge_sort(products)->None:
    """merge sorts products"""
    if len(products) < 2:
        return None
    mid = len(products) // 2
    A = products[:mid]
    B = products[mid:]
    merge_sort(A)
    merge_sort(B)
    merge(A, B, products)

def merge(A, B, products):
    """helper function for merge sort"""
    i = 0
    j = 0
    while i < len(A) and j < len(B):
        if A[i].get_id() < B[j].get_id():
            products[i+j] = A[i]
            i += 1
        else:
            products[i+j] = B[j]
            j += 1
    products[i+j:] = A[i:] + B[j:]

def quick_sort(products, left = 0, right = None):
    """quick sorts products"""
    if right is None:
        right = len(products)
    if right - left > 1:
        mid = partition(products, left, right)
        quick_sort(products, left, mid)
        quick_sort(products, mid+1, right)

def partition(products, left, right):
    """helper function for quick sort and quick select"""
    pivot = right - 1
    i = left
    j = pivot - 1
    while i<j:
        while products[i].get_id() < products[pivot].get_id():
            i += 1
        while i < j and products[j].get_id() >= products[pivot].get_id():
            j -= 1
        if i < j:
            products[i], products[j] = products[j], products[i]
    if products[pivot].get_id() <= products[i].get_id():
        products[pivot], products[i] = products[i], products[pivot]
        pivot = i
    return pivot

def quick_select(products, k):
    """quick selects products"""
    if k < 1 or k > len(products):
        raise ValueError("k not valid")
    return _quickselect(products, k, 0, len(products))

def _quickselect(products, k, left, right):
    """helper function for quick select"""
    pivot = partition(products, left, right)
    if k <= pivot:
        return _quickselect(products, k, left, pivot)
    elif k == pivot + 1:
        return products[pivot]
    else:
        return _quickselect(products, k, pivot+1, right)
