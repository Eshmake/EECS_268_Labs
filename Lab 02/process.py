#process.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/10/2024
Lab: lab02
Last modified: 02/10/2024
Purpose: A program that defines a class representing a process as a data type. A process
is part of a CPU queue and contains a call stack of function objects.
'''

from stack import Stack
from function import Function

class Process:
    def __init__(self, name):
        self._callStack = Stack()
        self._name = name
        self._callStack.push(Function("main", False))


    def getName(self):
        return self._name


    def callFunc(self, name, canHandle):
        print(f"{self._name} calls {name}")
        self._callStack.push(Function(name, canHandle))


    def retFunc(self):
        print(f"{self._name} returns from {self._callStack.peek().getName()}")
        self._callStack.pop()

        return not self._callStack.is_empty()
    

    def raiseExc(self):

        print(f"{self._name} raises exception from {self._callStack.peek().getName()}")

        print(f"{self._callStack.peek().getName()} removed from {self._name}")
        self._callStack.pop()
       
        done = False

        while(True):

            try:
                func = self._callStack.peek()
            except:
                return False

            if(func.getCanHandle()):
                print(f"{func.getName()} from {self._name} handled exception")
                return True
            else:
                print(f"{func.getName()} removed from {self._name}")
                self._callStack.pop()

