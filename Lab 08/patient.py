#patient.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/14/2024
Lab: lab08
Last modified: 04/14/2024
Purpose: A program that defines a class representing a Patient as a data type.
'''

class Patient:
    def __init__(self, firstName, lastName, age, illness, severity, arrivalNum):
        self.firstName = firstName
        self.lastName = lastName
        self.age = age
        self.illness = illness
        self.severity = severity
        self.arrivalNum = arrivalNum

    def __lt__(self, other):
        if(self.severity == other.severity):
            if(self.age == other.age):
                return self.arrivalNum > other.arrivalNum
            else:
                return self.age < other.age
        else:
            return self.severity < other.severity
        
    def __gt__(self, other):
        if(self.severity == other.severity):
            if(self.age == other.age):
                return self.arrivalNum < other.arrivalNum
            else:
                return self.age > other.age
        else:
            return self.severity > other.severity
        
    def __eq__(self, other):
        return self.severity == other.severity
        
    def __le__(self, other):
        if(self.severity == other.severity):
            if(self.age == other.age):
                return self.arrivalNum >= other.arrivalNum
            else:
                return self.age <= other.age
        else:
            return self.severity <= other.severity
        

    def __ge__(self, other):
        if(self.severity == other.severity):
            if(self.age == other.age):
                return self.arrivalNum <= other.arrivalNum
            else:
                return self.age >= other.age
        else:
            return self.severity >= other.severity
   
    def __str__(self):
        return f"""
Name: {self.firstName} {self.lastName}
Age: {self.age}
Suffers from: {self.illness}
Illness severity: {self.severity}"""
