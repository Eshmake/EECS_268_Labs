#browser.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/16/2024
Lab: lab03
Last modified: 02/17/2024
Purpose: A program that defines a class representing a web browser as a data type,
allowing the user to mimic certain web address commands.
'''

from linkedlist import LinkedList

class Browser:
    def __init__(self):
        self._webList = LinkedList()
        self._focus = None

    def getFocusIndex(self):
        if(self._webList.length == 0 or self._focus is None):
            return 0
        else:
            for index in range(self._webList.length()):
                if(self._webList.get_entry(index) == self._focus):
                    return index
    
    def navigate_to(self, url):
        if(self._webList.length() == 0):
            self._webList.insert(url, 0)
            self._focus = self._webList.get_entry(0)
        else:
            index = self.getFocusIndex()+1
            
            self._webList.insert(url, index)
            self._focus = url

            while(self.getFocusIndex() < self._webList.length()-1):
                self._webList.remove(index+1)
                    

    def forward(self):
        index = self.getFocusIndex()
        if(index < self._webList.length()-1):
            self._focus = self._webList.get_entry(index+1)

    def back(self):
        index = self.getFocusIndex()
        if(index > 0):
            self._focus = self._webList.get_entry(index-1)

    def history(self):
        history = "Oldest\n===========\n"

        for i in range(self._webList.length()):
            if(self._webList.get_entry(i) == self._focus):
                history += f"{self._focus} <==current\n"
            else:
                history += self._webList.get_entry(i) + "\n"

        history += "===========\nNewest"

        return history
        


