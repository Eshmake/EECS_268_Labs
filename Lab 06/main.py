#main.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 03/24/2024
Lab: lab06
Last modified: 03/24/2024
Purpose: A program that defines a main method which displays a UI menu
to user, and transfers program control to BST class.
''' 

from binarysearchtree import BinarySearchTree

def main():
    bst1 = BinarySearchTree()

    choice = 0

    print('''
Choices:

1) Add
2) Print
3) Quit
''')

    while(choice != 3):
        while(choice < 1 or choice > 3):
            try:   
                choice = int(input("Enter a choice: "))

                if(choice < 1 or choice > 3):
                    print("Invalid choice")
            except:
                print("Invalid choice")


        if(choice == 1):
            numList = input("Enter a CSV list of unique numbers: ").split(",")

            try:

                for num in numList:
                    bst1.add(int(num))

            except:
                print("No duplicates allowed")
                bst1.clear()

            choice = 0
            
        elif(choice == 2):
            valList = []

            travOption = 0

            while(travOption < 1 or travOption > 3):
                try:   
                    travOption = int(input("Enter a traversal option: "))

                    if(travOption < 1 or travOption > 3):
                        print("Invalid choice")
                except:
                    print("Invalid choice")

            
            if(travOption == 1):
                try:
                    print("Preorder: ")
                    bst1.preorder(visit)
                    print()

                
                except:
                    print("Tree is empty")


            elif(travOption == 2):
                try:
                    print("Inorder: ")
                    bst1.inorder(visit)
                    print()

                
                except:
                    print("Tree is empty")


            else:
                try:
                    print("Postorder: ")
                    bst1.postorder(visit)
                    print()

                
                except:
                    print("Tree is empty")

            
            choice = 0


def visit(val):
    print(val, end=" ")
        

main()
