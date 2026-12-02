import unittest

from cart import ShoppingCart
from customer import Customer
from linked_list import LinkedList
from node import Node
from order import Order
from order_queue import OrderQueue
from product import Product
from stack import Stack
from store import Store
from algorithms import *
from hash_mapping import HashMapping
from bst import BSTNode
from priority_queue import *

class Test(unittest.TestCase):
    def test_bst(self):
        #5 tests: get, floor/ceil, remove, duplicate price values, boundary cases
        self.assertEqual()
    def test_rotations(self):
        #2 tests: left rotation, right rotation, insertion-triggered rotation
        self.assertEqual()
    def test_heap_priority_queue(self):
        #4 tests: insert/find_min/remove_min, empty queue, duplicate priorities, heap behavior
        self.assertEqual()
    def test_store_integration(self):
        #4 tests: price floor/ceil lookup, priority order processing, invalid priority/order, M4 integration
        self.assertNotEqual()

unittest.main()