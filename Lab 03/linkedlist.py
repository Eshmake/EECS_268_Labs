#linkedlist.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/16/2024
Lab: lab03
Last modified: 02/17/2024
Purpose: A program that defines a class representing a linked list as a data type.
'''

from node import Node

class LinkedList:
    def __init__(self):
        self._front = None
        self._length = 0

    def length(self):
        return self._length

    def get_entry(self, index):
        jumper = self._front

        try:
            for _ in range(index):
                jumper = jumper.next
        
            return jumper.entry
        
        except:
            raise RuntimeError('Invalid Index')
        
    
    def insert(self, entry, index):
        if(index > self._length or index < 0):
            raise IndexError('Invalid Index')
        elif(index == 0):
            temp = Node(entry)
            temp.next = self._front
            self._front = temp

            self._length += 1
        else:
            before = self._front
            target = self._front
            temp = Node(entry)

            for _ in range(1, index+1):
                before = target
                target = target.next
                
            temp.next = target
            before.next = temp

            self._length += 1

    
    def remove(self, index):
        if(index < 0 or index >= self._length):
            raise IndexError('Invalid Index')
        elif(index == 0):
            temp = self._front
            self._front = self._front.next
            self._length -= 1
            return temp.entry
        else:
            before = self._front

            for _ in range(index-1):
                before = before.next

            target = before.next
            after = target.next

            before.next = after

            self._length -= 1
            return target.entry
        
    def set_entry(self, index, entry):
        if(index >= self._length or index < 0):
            raise RuntimeError('Invalid Index')
        else:
            target = self._front

            for _ in range(index):
                target = target.next

            target.entry = entry


    def clear(self):
        self._front = None
        
       
        


            




