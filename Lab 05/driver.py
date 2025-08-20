#driver.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 03/13/2024
Lab: lab05
Last modified: 03/14/2024
Purpose: A program that defines a main method which obtains input file from user 
and transfers program control to Executive class.
'''

from executive import Executive

def main():
    file_name = input("Enter the input file: ")
    exec1 = Executive(file_name)
    exec1.run()

if __name__ == "__main__":
    main()


