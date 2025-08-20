#node.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/21/2024
Lab: lab09
Last modified: 04/21/2024
Purpose: A program that defines a class representing a node as a data type.
'''

class Node:
    def __init__(self, entry):
        self.entry = entry
        self.next = None

