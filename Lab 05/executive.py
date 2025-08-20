#executive.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 03/13/2024
Lab: lab05
Last modified: 03/15/2024
Purpose: A program that defines a class representing execution of program requirements as a data type.
'''

from maze import Maze

class Executive:
    def __init__(self, filename):
        self._filename = filename
        self._maze = None

        try: 

            file = open(self._filename, "r")
        
        except:
            raise RuntimeError("File does not exist")


        dim_list = file.readline().strip().split(" ")
        dim_tup = (int(dim_list[0]), int(dim_list[1]))

        start_list = file.readline().strip().split(" ")
        start_tup = (int(start_list[0]), int(start_list[1]))
        
        maze_list = []

        for line in file:
            line_list = []

            for space in line.strip():
                line_list.append(space)

            maze_list.append(line_list)

        file.close()

        self._maze = Maze(dim_tup, start_tup, maze_list)

 
    def run(self):
        self._maze.move(self._maze.getStartRow(), self._maze.getStartCol())

        for row in self._maze.getRunList():
            print("".join(row))

        print(f"Total eaten: {self._maze.getEaten()}")
