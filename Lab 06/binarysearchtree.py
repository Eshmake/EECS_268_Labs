#binarysearchtree.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 03/24/2024
Lab: lab06
Last modified: 03/24/2024
Purpose: A program that defines a class representing a binary search
tree as a data type.
'''

from binarynode import BinaryNode

class BinarySearchTree:
    def __init__(self):
        self._root = None

    def add(self, entry):
        if(self._root is None):
            self._root = BinaryNode(entry)
        else:
            self._rec_add(entry, self._root)

    def _rec_add(self, entry, currNode):
        if(entry < currNode.entry):
            if(currNode.left is None):
                currNode.left = BinaryNode(entry)
            else:
                self._rec_add(entry, currNode.left)
        elif(entry > currNode.entry):
            if(currNode.right is None):
                currNode.right = BinaryNode(entry)
            else:
                self._rec_add(entry, currNode.right)
        else:
            raise ValueError("Duplicate")
        

    def preorder(self, visitFunc):
        if(self._root is None):
            raise ValueError("Tree is empty")
        else:
            self._rec_preorder(visitFunc, self._root)

    def _rec_preorder(self, visitFunc, currNode):
        if(currNode is None):
            return
        
        else:
            visitFunc(currNode.entry)
      
            self._rec_preorder(visitFunc, currNode.left)

            self._rec_preorder(visitFunc, currNode.right)


    def inorder(self, visitFunc):
        if(self._root is None):
            raise ValueError("Tree is empty")
        else:
            self._rec_inorder(visitFunc, self._root)

    def _rec_inorder(self, visitFunc, currNode):
        if(currNode is None):
            return
        
        else:
            self._rec_inorder(visitFunc, currNode.left)

            visitFunc(currNode.entry)

            self._rec_inorder(visitFunc, currNode.right)


    
    def postorder(self, visitFunc):
        if(self._root is None):
            raise ValueError("Tree is empty")
        else:
            self._rec_postorder(visitFunc, self._root)

    def _rec_postorder(self, visitFunc, currNode):
        if(currNode is None):
            return
        
        else:
            self._rec_postorder(visitFunc, currNode.left)

            self._rec_postorder(visitFunc, currNode.right)

            visitFunc(currNode.entry)

        
    def clear(self):
        self._root = None

            
            

