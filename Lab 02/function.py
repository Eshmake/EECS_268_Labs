#function.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/10/2024
Lab: lab02
Last modified: 02/10/2024
Purpose: A program that defines a class representing a function as a data type.
'''

class Function:
    def __init__(self, name, canHandle):
        self._name = name
        self._canHandle = canHandle

    def getName(self):
        return self._name
    
    def getCanHandle(self):
        return self._canHandle




