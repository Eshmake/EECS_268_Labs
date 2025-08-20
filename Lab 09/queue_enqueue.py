#queue_enqueue.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/21/2024
Lab: lab09
Last modified: 04/22/2024
Purpose: A program that records the time to enqueue an item to a queue of incrementing
size, and then graphs the results.
'''

import time as t
import matplotlib.pyplot as plt

from linkedqueue import LinkedQueue


plotVals = {}
vals = 0

for _ in range(100):

    vals += 1000
    queue1 = LinkedQueue()

    for n in range(vals):
        queue1.enqueue(n)


    start_time = t.process_time_ns()

    
    queue1.enqueue(vals+1)

    end_time = t.process_time_ns()

    plotVals[vals] = end_time - start_time



fig = plt.figure(figsize = (5, 5))
 

plt.plot(list(plotVals.keys()), list(plotVals.values()))

plt.xlabel("Size of Queue")
plt.ylabel("Time taken (ns)")
plt.title("Time taken for enqueue")

plt.show()




