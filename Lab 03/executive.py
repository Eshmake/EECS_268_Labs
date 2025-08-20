#executive.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/16/2024
Lab: lab03
Last modified: 02/17/2024
Purpose: A program that defines a class representing execution of program requirements as a data type.
'''

from browser import Browser

class Executive:
    def __init__(self, filename):
        self._filename = filename
        self._commList = []

        file = open(self._filename, "r")

        for line in file:
            self._commList.append(line.strip().split(" "))
        
        file.close()


    def run(self):
        browser1 = Browser()

        for command in self._commList:
            if(command[0] == "NAVIGATE"):
                browser1.navigate_to(command[1])
            
            elif(command[0] == "BACK"):
                browser1.back()

            elif(command[0] == "FORWARD"):
                browser1.forward()

            elif(command[0] == "HISTORY"):
                print(f"\n{browser1.history()}")

