#linkedqueue.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/21/2024
Lab: lab09
Last modified: 04/21/2024
Purpose: A program that defines a class representing a linked queue as a data type.
'''

from node import Node
class LinkedQueue:
    def __init__(self):
        self._back = None
        self._front =  None

    def enqueue(self, add_val):
        if(self._front is None):
            self._front = Node(add_val)
            self._back = self._front
        else:
            temp = Node(add_val)
            self._back.next = temp
            self._back = temp

    def dequeue(self, rem_val):
        if(self._front is None):
            raise RuntimeError
        elif(self._front == self._back):
            temp = self._front
            self._front = None
            self._back = None
            return temp.entry
        else:
            temp = self._front
            self._front = temp.next
            return temp.entry
        
    def peek(self):
        return self._front.entry
    
    def is_empty(self):
        return self._front is None
        