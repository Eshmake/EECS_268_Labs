#cpu_scheduler.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/10/2024
Lab: lab02
Last modified: 02/10/2024
Purpose: A program that defines a class representing a CPU Scheduler as a data type, 
which manages a linked queue of Process objects.
'''

from process import Process
from linkedqueue import LinkedQueue

class CPU_Scheduler:

    def __init__(self):
        self._processQueue = LinkedQueue()

    def getQueue(self):
        return self._processQueue

    def addProcess(self, name):
        print(f"{name} added to queue")
        self._processQueue.enqueue(Process(name))

    def backProcess(self):
        process = self._processQueue.dequeue()
        self._processQueue.enqueue(process)

    def remProcess(self):
        print(f"{self._processQueue.peek_front().getName()} process has ended")
        self._processQueue.dequeue()

    

