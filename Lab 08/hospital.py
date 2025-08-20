#hospital.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/14/2024
Lab: lab08
Last modified: 04/14/2024
Purpose: A program that defines a class representing a hospital simulator as a data type.
'''

from maxheap import MaxHeap
from patient import Patient

class Hospital:
    def __init__(self):
        self._patients = MaxHeap()

    def arrive(self, patient):
        self._patients.add(patient)

    def next(self):
        try:
            print(f"""Next patient:
{self._patients.getRoot()}
""")
        except:
            print("There is no patient next.\n")

    def treat(self):
        try:
            self._patients.remove()
        except:
            print("There are no patients to be treated\n")
        

    def count(self):
        print(f"There are {self._patients.getLength()} patients waiting.\n")

