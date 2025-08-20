#maxheap_add.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/21/2024
Lab: lab09
Last modified: 04/22/2024
Purpose: A program that records the time to add a value to a max heap of incrementing
size, and then graphs the results.
'''

import time as t
import matplotlib.pyplot as plt

from maxheap import MaxHeap


plotVals = {}
vals = 0

for _ in range(100):

    vals += 1000
    mh1 = MaxHeap()

    for n in range(vals):
        mh1.add(n)


    start_time = t.process_time_ns()
    
    mh1.add(vals+1)

    end_time = t.process_time_ns()


    plotVals[vals] = end_time - start_time



fig = plt.figure(figsize = (5, 5))
 

plt.plot(list(plotVals.keys()), list(plotVals.values()))

plt.xlabel("Size of MaxHeap")
plt.ylabel("Time taken (ns)")
plt.title("Time taken to add to MaxHeap")

plt.show()




