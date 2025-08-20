#driver.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 04/05/2024
Lab: lab07
Last modified: 04/06/2024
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