from product import Product
from order import Order
from order_queue import OrderQueue
from stack import Stack
from algorithms import *
from hash_mapping import HashMapping
from bst import BSTNode
from priority_queue import *

class Store:
    """Represents a store which manages all the products and customers"""
    def __init__(self):
        """Establishes a store that manages the products and customers"""
        self.products = []
        self.customers = []
        self.orders = []
        self.orderqueue = OrderQueue()
        self.order_history = Stack()
        self.ordercounter = 0
        self.hashmapping = HashMapping()
        self.price_bst = None
        self.priority_queue = HeapPriorityQueue()
        self.rush_ids = set()

    def add_product(self, product):
        """Adds a product if the ID does not already exist"""
        for i in range(len(self.products)):
            if (self.products[i].get_id() == product.get_id()):
                return False
        self.products.append(product)
        self.hashmapping.put(product.get_id(), product)
        if self.price_bst is None:
            self.price_bst = BSTNode(product.price, product)
        else:
            self.price_bst = self.price_bst.put(product.price, product)
        return True
    
    def find_product(self, product_id):
        """Return the product if the ID exists, given the ID, or None if the ID is not found"""
        if self.hashmapping.__contains__(product_id):
            return self.hashmapping.get(product_id)
        return None
                 
    def add_customer(self, customer):
        """Adds a customer that does not yet exist if the ID is not found"""
        for i in range(len(self.customers)):
            if (self.customers[i].get_id() == customer.get_id()):
                return False
        self.customers.append(customer)
        return True

    def find_customer(self, customer_id):
        """Returns the customer based off the ID, or returns None if the ID does not exist"""
        for i in range(len(self.customers)):
            if (self.customers[i].get_id() == customer_id):
                return self.customers[i]
        return None
    
    def find_order(self, order_id: str) -> Order | None:
        for order in self.orders:
            if order.get_id() == order_id:
                return order
        return None
            
    def get_orders(self) -> list[Order]:
        return list(self.orders)

    def checkout(self, customer_id: str) -> Order | None:
        customer = self.find_customer(customer_id)
        if customer is None:
            return None
        cart = customer.get_cart()
        if cart.is_empty():
            return None
        self.ordercounter += 1
        order = Order(f"O{self.ordercounter}", customer, cart.get_items())
        self.orders.append(order)
        self.orderqueue.enqueue(order)
        cart.clear()
        return order
    
    def process_next_order(self) -> Order | None:
        order = self.orderqueue.dequeue()
        while order is not None and order.get_id() in self.rush_ids:
            order = self.orderqueue.dequeue()
        if order is None:
            return None
        order.set_status("PROCESSING")
        self.order_history.push(order)
        return order

    def get_order_history(self) -> list[Order]:
        return self.order_history.to_list()

    def bubble_sort_products(self) -> None:
        """bubble sorts products"""
        bubble_sort(self.products)

    def selection_sort_products(self) -> None:
        """selection sorts products"""
        selection_sort(self.products)

    def insertion_sort_products(self) -> None:
        """insertion sorts products"""
        insertion_sort(self.products)

    def binary_search_product(self, product_id: str) -> Product | None:
        """binary search on products"""
        return store_binary_search(self.products, product_id)

    def recursive_catalog_total(self) -> float:
        """recursively calculates total price"""
        return recursive_total_price(self.products)

    def calculate_change(self, coins: list[int], amount: int) -> int:
        """finds fewest coins to give change"""
        return fewest_coins(coins, amount)

    def merge_sort_products(self) -> None:
        """merge sorts products"""
        merge_sort(self.products)

    def quick_sort_products(self) -> None:
        """quick sorts products"""
        quick_sort(self.products)

    def quick_select_product(self, k: int) -> Product:
        """quick selects k smallest product"""
        return quick_select(self.products, k)

    def find_product_at_or_below_price(self, price):
        '''returns product at or below price'''
        if self.price_bst.floor(price):
            return self.price_bst.floor(price).value[0]
        else:
            return None

    def find_product_at_or_above_price(self, price):
        '''returns product at or above price'''
        if self.price_bst.ceil(price):
            return self.price_bst.ceil(price).value[0]
        else:
            return None

    def add_priority_order(self, order_id, priority):
        '''adds order to the priority queue'''
        if priority not in {1, 2, 3}:
            return False
        order = self.find_order(order_id)
        if order is None:
            return False
        else:
            self.priority_queue.insert(order, priority)
            self.rush_ids.add(order_id)
            return True

    def process_priority_order(self):
        '''processes order in the priority queue'''
        return self.priority_queue.remove_min()