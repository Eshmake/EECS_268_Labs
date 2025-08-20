#stack.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/10/2024
Lab: lab02
Last modified: 02/10/2024
Purpose: A program that defines a class representing a stack as a data type.
'''

from node import Node

class Stack():
    def __init__(self):
        self._top = None

    def is_empty(self):
        return self._top is None

    def push(self, entry):
        temp = self._top
        self._top = Node(entry)
        self._top.next = temp

    def pop(self):
        if(self._top is None):
            raise RuntimeError
        else:
            temp = self._top
            self._top = self._top.next 
            return temp.entry
        
    def peek(self):
        if (self._top is None):
            raise RuntimeError
        else:
            return self._top.entry