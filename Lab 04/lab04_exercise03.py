#lab04_exercise03.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/22/2024
Lab: lab04
Last modified: 02/22/2024
Purpose: A program that defines a function implementing
the Fibonacci sequence, which provides the user with 
a mode to retrieve the seq. value at a given term, and
another to check presence of a given value in the sequence. 
'''

def rec_fibonacci(mode, value):
    if(mode == '-i'):
        if(value == 0):
            return 0
        elif(value == 1):
            return 1
        else:
            return rec_fibonacci('-i', value-1) + rec_fibonacci('-i', value-2)
    else:
        num = 0
        term = 0
        while(num < value):
            num = rec_fibonacci('-i', term)
            term += 1

        if(num == value):
            return f"{value} is in the sequence"
        else:
            return f"{value} is not in the sequence"

def main():
    check = False
    
    while(not check):
        try:
            choice = input("Enter mode and value: ").split(" ")

            if(len(choice) == 2):
                check1 = True

                mode = choice[0]
                value = choice[1]

                if(mode == '-i' or mode == '-v'):
                    value = int(value)

                    if(mode == '-i'):
                        if(value >= 0):
                            check = True
                        else:
                            print("Invalid input")
                    else:
                        check = True
                else:
                    print("Invalid input")
                
            else:
                print("Invalid input")
        
        except:
            print("Invalid input")
            
                
    print(rec_fibonacci(mode, value))
    

main()