#binarysearchtree.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/05/2024
Lab: lab07
Last modified: 04/06/2024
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
        
        
   
    def search(self, key):
        return self._rec_search(key, self._root)
        

    def _rec_search(self, key, currNode):
        if(currNode is None):
            raise KeyError
        elif(key < currNode.entry):
                return self._rec_search(key, currNode.left)
        elif(key > currNode.entry):
            return self._rec_search(key, currNode.right)
        else:
            return currNode.entry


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

    
    def remove(self, key):

        target = self._rec_findNode(key, self._root)

        if(target.left is None and target.right is None):
            if(target == self._root):
                self._root = None
            else:
                parent = self._rec_findParent(key, self._root)

                if(parent.left == target):
                    parent.left = None
                else:
                    parent.right = None

        elif(target.left is None):
            if(target == self._root):
                self._root = target.right
            else:
                parent = self._rec_findParent(key, self._root)

                if(parent.left == target):
                    parent.left = target.right
                else:
                    parent.right = target.right
        
        elif(target.right is None):
            if(target == self._root):
                self._root = target.left
            else:
                parent = self._rec_findParent(key, self._root)

                if(parent.left == target):
                    parent.left = target.left
                else:
                    parent.right = target.left
        
        else:
            currNode = target.left
            
            while(currNode.right is not None):
                currNode = currNode.right
            
            replace = currNode.entry
            
            self.remove(replace)

            target.entry = replace


    def _rec_findNode(self, key, currNode):
        if(currNode is None):
            raise KeyError
        elif(currNode.entry == key):
            return currNode
        else:
            if(key > currNode.entry):
                return self._rec_findNode(key, currNode.right)
            else:
                return self._rec_findNode(key, currNode.left)


    def _rec_findParent(self, key, currNode):
        if(currNode is None):
            raise KeyError
        if(currNode.left is not None):
            if(currNode.left.entry == key):
                return currNode
        if(currNode.right is not None):
            if(currNode.right.entry == key):
                return currNode
        
        if(key > currNode.entry):
            return self._rec_findParent(key, currNode.right)
        else:
            return self._rec_findParent(key, currNode.left)


    def copy(self):
        copyTree = BinarySearchTree()
        copyTree._rec_copy(self._root)

        return copyTree
    

    def _rec_copy(self, currNode):
        if(currNode is None):
            return
        else:
            self.add(currNode.entry)
            self._rec_copy(currNode.left)
            self._rec_copy(currNode.right)
    


      
