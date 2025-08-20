#linkedList_getEntry_print.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/21/2024
Lab: lab09
Last modified: 04/22/2024
Purpose: A program that records the time to print all elements of a linked list of incrementing
size with get_entry(), and then graphs the results.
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
    
    for i in range(list1.length()):
        
        print(list1.get_entry(i))

    end_time = t.process_time_ns()


    plotVals[vals] = end_time - start_time



fig = plt.figure(figsize = (5, 5))
 

plt.plot(list(plotVals.keys()), list(plotVals.values()))

plt.xlabel("Size of LinkedList")
plt.ylabel("Time taken (ns)")
plt.title("Time taken to print every element")

plt.show()




