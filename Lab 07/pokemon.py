#pokemon.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/05/2024
Lab: lab07
Last modified: 04/06/2024
Purpose: A program that defines a class representing a Pokemon as a data type.
'''

class Pokemon:
    def __init__(self, name_US, num, name_Japan):
        self.name_US = name_US
        self.num = num
        self.name_Japan = name_Japan

    def __lt__(self, other):
        if (isinstance(other, int)):
            return self.num < other
        else:
            return self.num < other.num
        
    def __gt__(self, other):
        if(isinstance(other, int)):
            return self.num > other
        else:
            return self.num > other.num
        
    def __eq__(self, other):
        if(isinstance(other, int)):
            return self.num == other
        else:
            return self.num == other.num
   
    def __str__(self):
        return f"{self.name_US}, {self.name_Japan}, {self.num}" 
