#executive.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/05/2024
Lab: lab07
Last modified: 04/06/2024
Purpose: A program that defines a class representing execution of program requirements as a data type.
'''

from binarysearchtree import BinarySearchTree
from pokemon import Pokemon

class Executive:
    def __init__(self, filename):
        self._filename = filename
        self._pokeTree = BinarySearchTree()
        self._copyTree = None

        file = open(self._filename, "r")

        for line in file:
            lineTup = tuple(line.strip().split("\t"))

            self._pokeTree.add(Pokemon(lineTup[0], int(lineTup[1]), lineTup[2]))

    
    def run(self):
        choice = 0

    
        while(choice != 6):
            choice = 0
            while(choice < 1 or choice > 6):
                try:   
                    print('''
Choices:

1) Add
2) Search
3) Print
4) Remove
5) Copy             
6) Quit
''')
                    choice = int(input("Enter a choice: "))

                    if(choice < 1 or choice > 6):
                        print("Invalid choice")
                except:
                    print("Invalid choice")


            if(choice == 1):
                currTree = self._pokeTree

                if(self.isCopy()):
                    if(self.treeOption() == 2):
                        currTree = self._copyTree

                pokeTup = tuple(input("Enter a US pokemon name, a pokedex number, and a Japanese Pokemon name, respectively (CSV): ").strip().split(","))

                try:

                    currTree.add(Pokemon(pokeTup[0], int(pokeTup[1]), pokeTup[2]))                        

                except:
                    print("No duplicates allowed")

                

            elif(choice == 2):
                
                currTree = self._pokeTree

                if(self.isCopy()):
                    if(self.treeOption() == 2):
                        currTree = self._copyTree
                    
                
                num = int(input("Enter a pokedex number (id): "))

                try:
                    self.visit(currTree.search(num))
                
                except:
                    print("Desired pokemon does not exist")

                
                
               
                
            
            elif(choice == 3):

                travOption = 0

                while(travOption < 1 or travOption > 3):
                    try:   
                        print(
"""
1) Preorder
2) Inorder
3) Postorder
""")
                        travOption = int(input("Enter a traversal option: "))


                        if(travOption < 1 or travOption > 3):
                            print("Invalid choice")
                    except:
                        print("Invalid choice")

            
                if(travOption == 1):
                    try:
                        print("Preorder: ")
                        self._pokeTree.preorder(self.visit)
                        print()

                
                    except:
                        print("Tree is empty")


                elif(travOption == 2):
                    try:
                        print("Inorder: ")
                        self._pokeTree.inorder(self.visit)
                        print()

                
                    except:
                        print("Tree is empty")


                else:
                    try:
                        print("Postorder: ")
                        self._pokeTree.postorder(self.visit)
                        print()

                
                    except:
                        print("Tree is empty")


            elif(choice == 4):
                currTree = self._pokeTree

                if(self.isCopy()):
                    if(self.treeOption() == 2):
                        currTree = self._copyTree

                num = int(input("Enter a pokedex number (id): "))
                

         
                try:

                    currTree.remove(num)
                    
                except:

                    print("Desired pokemon does not exist")


            elif(choice == 5):
                if(self.isCopy()):
                    print("A copy already exists")
                else:
                    self._copyTree = self._pokeTree.copy()


                
            

    def visit(self, val):
        print(val)

    def isCopy(self):
        return self._copyTree is not None
    

    def treeOption(self):
        print(
"""
1) Original
2) Copy
""")
        return int(input("Which tree would you like to use?: "))
        



    