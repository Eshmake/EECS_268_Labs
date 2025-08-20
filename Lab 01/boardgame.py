'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/03/2024
Lab: lab01
Last modified: 02/03/2024
Purpose: A program that defines a class representing a board game as a data type.
'''

class BoardGame:
    def __init__(self, name, gibrat, bavg, avgwt, yearpub, bggbest):

        playerList1 = []
        playerList2 = []
        playerList1 = bggbest.split(",")
        for n in playerList1:
            playerList2.append(int(n))


        self._name = name
        self._gibbonsrating = gibrat
        self._baverage = bavg
        self._avgweight = avgwt
        self._yearpublished = yearpub
        self._bggbestplayers = playerList2

    def getName(self):
        return self._name
    
    def setName(self, new_name):
        self._name = new_name
    
    def getGibRat(self):
        return self._gibbonsrating
    
    def setGibRat(self, new_gibrat):
        self._gibbonsrating = new_gibrat

    def getBavg(self):
        return self._baverage
    
    def setBavg(self, new_bavg):
        self._baverage = new_bavg

    def getAvgWeight(self):
        return self._avgweight
    
    def setAvgWeight(self, new_avgwt):
        self._avgweight = new_avgwt

    def getYearPub(self):
        return self._yearpublished
    
    def setYearPub(self, new_yearpub):
        self._yearpublished = new_yearpub

    def getBggBest(self):
        return self._bggbestplayers
    
    def setBggBest(self, new_bggbest):
        self._bggbestplayers = new_bggbest


        