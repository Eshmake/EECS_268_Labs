#maze.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 03/13/2024
Lab: lab05
Last modified: 03/15/2024
Purpose: A program that defines a class representing maze as a data type.
'''

class Maze:
    def __init__(self, dim_tup, start_tup, maze_list):
        self._dimTup = dim_tup
        self._startTup = start_tup
        self._mazeList = maze_list

        self._totalEaten = 0

        self._currSewer = 0

        self._runList = []

        for row in self._mazeList:
            row_list = []

            for col in row:
                row_list.append(col)

            self._runList.append(row_list)

        
        self._positions = [(-1, 0), (0, 1), (1, 0), (0, -1)]

        
        if(self._dimTup[0] < 1):
            raise RuntimeError("Invalid number of rows")
        if(self._dimTup[1] < 1):
            raise RuntimeError("Invalid number of columns")
        if(self._startTup[0] < 0 or self._startTup[0] >= self._dimTup[0]):
            raise RuntimeError("Start row position is invalid")
        if(self._startTup[1] < 0 or self._startTup[1] >= self._dimTup[1]):
            raise RuntimeError("Start column position is invalid")
        
            

    def getStartRow(self):
        return self._startTup[0]
    
    def getStartCol(self):
        return self._startTup[1]


    def move(self, row, col):
        if(self.is_B(row, col)):
            return
        
        
        if(not self.is_Sewer(row, col)):
            self.mark(row, col)
            
            if(self.is_Person(row, col)):
                self._totalEaten += 1
            
        else:
            if(not self.canMoveUp(row, col) and not self.canMoveRight(row, col) and not self.canMoveDown(row, col) and not self.canMoveLeft(row, col)):
                sewers = self.getSewers()

                if(self._currSewer < len(sewers)-1):
                    
                    self._currSewer += 1
                
                    row, col = sewers[self._currSewer][0], sewers[self._currSewer][1]

            
        for pos in self._positions:
            row2 = row+pos[0]
            col2 = col+pos[1]
            if(0 <= row2 <= self._dimTup[0]-1 and 0 <= col2 <= self._dimTup[1]-1):
                if(not self.is_Building(row2, col2)):
                    self.move(row2, col2)

            

    def getSewers(self):
        sewer_List = []

        for row in range(len(self._mazeList)):
            for col in range(len(self._mazeList[0])):
                if(self.is_Sewer(row, col)):
                    sewer_List.append((row, col))

        return sewer_List


    def getEaten(self):
        return self._totalEaten
    
    def getRunList(self):
        return self._runList

    def is_Building(self, *args):
        if(len(args) == 0):
            return self._mazeList[self._currSpace[0]][self._currSpace[1]] == "#"
        else:
            return self._mazeList[args[0]][args[1]] == "#"

    def is_Street(self, *args):
        if(len(args) == 0):
            return self._mazeList[self._currSpace[0]][self._currSpace[1]] == "S"
        else:
            return self._mazeList[args[0]][args[1]] == "S"
        
    
    def is_Person(self, *args):
        if(len(args) == 0):
            return self._mazeList[self._currSpace[0]][self._currSpace[1]] == "P"
        else:
            
            return self._mazeList[args[0]][args[1]] == "P"
        

    def is_Sewer(self, *args):
        if(len(args) == 0):
            return self._mazeList[self._currSpace[0]][self._currSpace[1]] == "@"
        else:
            return self._mazeList[args[0]][args[1]] == "@"
    
    def is_B(self, *args):
        if(len(args) == 0):
            return self._runList[self._currSpace[0]][self._currSpace[1]] == "B"
        else:
            return self._runList[args[0]][args[1]] == "B"
        

    def mark(self, row, col):
        self._runList[row][col] = "B"
    

    def canMoveUp(self, row, col):
        if(row == 0):
            return False
        elif((self.is_Street(row-1, col) or self.is_Person(row-1, col) or self.is_Sewer(row-1, col)) and not self.is_B(row-1, col)):
            return True
        else:
            return False
        
    def canMoveRight(self, row, col):
        if(col == self._dimTup[1]-1):
            return False
        elif((self.is_Street(row, col+1) or self.is_Person(row, col+1) or self.is_Sewer(row, col+1)) and not self.is_B(row, col+1)):
            return True
        else:
            return False
        
    def canMoveDown(self, row, col):
        if(row == self._dimTup[0]-1):
            return False
        elif((self.is_Street(row+1, col) or self.is_Person(row+1, col) or self.is_Sewer(row+1, col)) and not self.is_B(row+1, col)):
            return True
        else:
            return False
        
    
    def canMoveLeft(self, row, col):
        if(col == 0):
            return False
        elif((self.is_Street(row, col-1) or self.is_Person(row, col-1) or self.is_Sewer(row, col-1)) and not self.is_B(row, col-1)):
            return True
        else:
            return False






