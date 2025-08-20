#linkedList_getEntry_last.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/21/2024
Lab: lab09
Last modified: 04/21/2024
Purpose: A program that records the time to conduct get_entry() at last index of a linked list of incrementing
size, and then graphs the results.
'''

import time as t
import matplotlib.pyplot as plt

from linkedlist import LinkedList



plotVals = {}
vals = 0

for _ in range(100):

    vals += 1000
    list1 = LinkedList()

    for n in range(vals):
        list1.insert(n, list1.length())


    start_time = t.process_time_ns()
    
    list1.get_entry(list1.length()-1)

    end_time = t.process_time_ns()


    plotVals[vals] = end_time - start_time



fig = plt.figure(figsize = (5, 5))
 

plt.plot(list(plotVals.keys()), list(plotVals.values()))

plt.xlabel("Size of LinkedList")
plt.ylabel("Time taken (ns)")
plt.title("Time taken to get last entry")

plt.show()




