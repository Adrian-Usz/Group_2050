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

class Test(unittest.TestCase):
    def test_merge_sort(self):
        #3 test, empty/one item, reverse order, duplicates
        mouse = Product("P100", "Wireless Mouse", 29.99)
        keyboard = Product("P101", "Keyboard", 59.99)
        headphones = Product("P102", "Headphones", 39.99)
        b = [mouse, keyboard, headphones]
        a = [headphones, keyboard, mouse]
        merge_sort(a)
        self.assertEqual(a, b)
        c = [mouse]
        merge_sort(c)
        self.assertEqual(c, [mouse])
        d = [keyboard, mouse, mouse]
        merge_sort(d)
        self.assertEqual(d, [mouse, mouse, keyboard])
    def test_quick_sort(self):
        #3 test, empty/one item, reverse order, duplicates
        mouse = Product("P100", "Wireless Mouse", 29.99)
        keyboard = Product("P101", "Keyboard", 59.99)
        headphones = Product("P102", "Headphones", 39.99)
        b = [mouse, keyboard, headphones]
        a = [headphones, keyboard, mouse]
        quick_sort(a)
        self.assertEqual(a, b)
        c = [mouse]
        quick_sort(c)
        self.assertEqual(c, [mouse])
        d = [keyboard, mouse, mouse]
        quick_sort(d)
        self.assertEqual(d, [mouse, mouse, keyboard])
    def test_quick_select(self):
        #3 tests: first rank, middle rank, invalid rank
        mouse = Product("P100", "Wireless Mouse", 29.99)
        keyboard = Product("P101", "Keyboard", 59.99)
        headphones = Product("P102", "Headphones", 39.99)
        a = [mouse, keyboard, headphones]
        self.assertEqual(quick_select(a, 1), mouse)
        a = [mouse, keyboard, headphones]
        self.assertEqual(quick_select(a, 2), keyboard)
        a = [mouse, keyboard, headphones]
        self.assertEqual(quick_select(a, 3), headphones)

    def test_hash_mapping(self):
        #3 tests: put/get, update, collision/rehash
        mapping = HashMapping()
        mapping.put(1, "a")
        self.assertEqual(mapping.get(1), "a")
        mapping.put(1, "b")
        self.assertEqual(mapping.get(1), "b")
        map = HashMapping()
        for i in range(16):
            map.put(i, i)
        self.assertNotEqual(map._size, 2)

    def test_store_integration(self):
        #3 test: sorting, quickseelct, hash, findproduct
        store = Store()
        mouse = Product("P100", "Wireless Mouse", 29.99)
        keyboard = Product("P101", "Keyboard", 59.99)
        headphones = Product("P102", "Headphones", 39.99)
        for i in [headphones, keyboard, mouse]:
            store.add_product(i)
        store.merge_sort_products()
        self.assertEqual(store.products, [mouse, keyboard, headphones])
        self.assertEqual(store.find_product("P101"), keyboard)
        self.assertEqual(store.quick_select_product(2), keyboard)

unittest.main()