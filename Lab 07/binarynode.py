#binarynode.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/05/2024
Lab: lab07
Last modified: 04/06/2024
Purpose: A program that defines a class representing a binary node as a data type.
'''


class BinaryNode:
    def __init__(self, entry):
        self.entry = entry
        self.left = None
        self.right = None
