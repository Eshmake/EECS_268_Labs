#stack_pop_all.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/21/2024
Lab: lab09
Last modified: 04/22/2024
Purpose: A program that records the time to pop a all items from a stack of incrementing
size, and then graphs the results.
'''

import time as t
import matplotlib.pyplot as plt

from stack import Stack


plotVals = {}
vals = 0

for _ in range(100):

    vals += 1000
    stack1 = Stack()

    for _ in range(vals):
        stack1.push(0)


    start_time = t.process_time_ns()

    while(not stack1.is_empty()):
        stack1.pop()

    end_time = t.process_time_ns()

    plotVals[vals] = end_time - start_time



fig = plt.figure(figsize = (5, 5))
 

plt.plot(list(plotVals.keys()), list(plotVals.values()))

plt.xlabel("Size of Stack")
plt.ylabel("Time taken (ns)")
plt.title("Time taken for popping all items in Stack")

plt.show()




