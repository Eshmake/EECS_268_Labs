#executive.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/14/2024
Lab: lab08
Last modified: 04/14/2024
Purpose: A program that defines a class representing execution of program requirements as a data type.
'''

from patient import Patient
from hospital import Hospital

class Executive:
    def __init__(self, filename):
        self._filename = filename
        self._commList = []

        file = open(self._filename, "r")

        for line in file:
            self._commList.append(line.strip().split(" "))
        
        file.close()


    def run(self):
        hospital1 = Hospital()

        order = 0
        for comm in self._commList:
            if(comm[0] == "ARRIVE"):
                order += 1
                comm.append(order)

                hospital1.arrive(Patient(comm[1], comm[2], int(comm[3]), comm[4], int(comm[5]), int(comm[6])))
            
            elif(comm[0] == "NEXT"):
                hospital1.next()

            elif(comm[0] == "TREAT"):
                hospital1.treat()

            else:
                hospital1.count()

                