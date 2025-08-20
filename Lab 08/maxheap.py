#maxheap.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/14/2024
Lab: lab08
Last modified: 04/14/2024
Purpose: A program that defines a class representing a max heap as a data type.
'''

class MaxHeap:
    def __init__(self):
        self._heap = []

    
    def add(self, entry):
        self._heap.append(entry)
        self._upheap(len(self._heap)-1)


    def _upheap(self, index):
        if(index == 0):
            return
        elif(self._heap[index] <= self._heap[(index-1)//2]):
            return
        else:
            temp = self._heap[index]
            self._heap[index] = self._heap[(index-1)//2]
            self._heap[(index-1)//2] = temp
            self._upheap((index-1)//2)


    def getLength(self):
        return len(self._heap)
    

    def remove(self):
        if(len(self._heap) == 0):
            raise IndexError
        
        elif(len(self._heap) == 1):

            return self._heap.pop()
        
        else:

            temp = self._heap[0]

            replace = self._heap.pop()
            self._heap[0] = replace
            self._downheap(0)

            return temp
        

    def _downheap(self, index):
        if(index == len(self._heap)-1):
            return
        elif(index == len(self._heap)-2):
            if(self._heap[index] >= self._heap[2*index+1]):
                 return
            else:
                 temp = self._heap[index]
                 self._heap[index] = self._heap[2*index+1]
                 self._heap[2*index+1] = temp

        else:
            if(self._heap[index] >= self._heap[2*index+1] and self._heap[index] >= self._heap[2*index+2]):
                return
            elif(self._heap[2*index+1] > self._heap[2*index+2]):
                temp = self._heap[index]
                self._heap[index] = self._heap[2*index+1]
                self._heap[2*index+1] = temp
                self._downheap(2*index+1)

            else:
                temp = self._heap[index]
                self._heap[index] = self._heap[2*index+2]
                self._heap[2*index+2] = temp
                self._downheap(2*index+2)
        

    def getRoot(self):
        return self._heap[0]


        


