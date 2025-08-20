#binarynode.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 03/24/2024
Lab: lab06
Last modified: 03/24/2024
Purpose: A program that defines a class representing a binary node as a data type.
'''

class BinaryNode:
    def __init__(self, entry):
        self.entry = entry
        self.left = None
        self.right = None