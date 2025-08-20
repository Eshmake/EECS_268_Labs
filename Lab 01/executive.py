'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/03/2024
Lab: lab01
Last modified: 02/03/2024
Purpose: A program that defines a class representing execution of the program
requirements as a data type, which also provides the user with a UI menu.
'''

from boardgame import BoardGame

class Executive:
    def __init__(self, filename):
        self._filename = filename
        self._gamesList = []

        file = open(self._filename, "r")
        next(file)
        
        for line in file:
            valList = line.strip().split("\t")
            
            self._gamesList.append(BoardGame(valList[0], float(valList[1]) , float(valList[2]), float(valList[3]), int(valList[4]), valList[5]))
        
        file.close()
    

    def run(self):
        choice = 0

        while(choice !=6):
            choice = int(input("Enter a choice: "))


            if(choice != 1 and choice != 2 and choice != 3 and choice != 4 and choice != 5 and choice != 6):
                print("Invalid choice")
            else:
                if(choice == 1):
                    self.ratingsOrder()

                elif(choice == 2):
                    year = int(input("Enter a year: "))

                    if(year < 0):
                        print("Invalid year")
                    else:
                        self.yearOrder(year)

                elif(choice == 3):
                    weight = float(input("Enter a weight: "))

                    if(weight < 0):
                        print("Invalid weight")
                    else:
                        self.weightOrder(weight)

                elif(choice == 4):
                    diff = float(input("Enter a difference: "))

                    if(diff < 0 or diff > 10):
                        print("Invalid difference")
                    else:
                        self.ratingDiff(diff)

                elif(choice == 5):
                    count = int(input("Enter a player count: "))
                    
                    if(count < 0):
                       print("Invalid count")
                    else:
                        self.playerCount(count)


    def printGame(self, game):
        bggBest1 = []

        for n in game.getBggBest():
            bggBest1.append(str(n))
        bggBest2 = ",".join(bggBest1)
        
        print(f"""
============
{game.getName()}	
{game.getGibRat()}	
{game.getBavg()}	
{game.getAvgWeight()}	
{game.getYearPub()}
{bggBest2}
============""")


    def ratingsOrder(self):
        ratingsList = []
        descendingList = []

        for game in self._gamesList:
            ratingsList.append(game.getGibRat())

        ratingsList.sort(reverse=True)

        for val in ratingsList:
            for game in self._gamesList:
                if (game.getGibRat() == val and game not in descendingList):
                    descendingList.append(game)
        
        for game in descendingList:
            self.printGame(game)
    

    def yearOrder(self, year):
        yearList = []

        for game in self._gamesList:
            if(game.getYearPub() == year):
                yearList.append(game)
            
        if(len(yearList) == 0):
                print("No games found")
        else:
            for game in yearList:
                self.printGame(game)

    def weightOrder(self, weight):
        weightList = []

        for game in self._gamesList:
            if(game.getAvgWeight() <= weight):
                weightList.append(game)
            
        if(len(weightList) == 0):
                print("No games found")
        else:
            for game in weightList:
                 self.printGame(game)

    
    def ratingDiff(self, diff):
        diffList = []

        for game in self._gamesList:
            if (abs(game.getGibRat() - game.getBavg()) >= diff):
                diffList.append(game)
            
        if(len(diffList) == 0):
            print("No games found")
        else:
            for game in diffList:
                 self.printGame(game)
    

    def playerCount(self, best):
        countList = []

        for game in self._gamesList:
            if (best in game.getBggBest()):
                countList.append(game)
            
        if(len(countList) == 0):
            print("No games found")
        else:
            for game in countList:
                 self.printGame(game)

    



            

            
                
                

        



        