#driver.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/10/2024
Lab: lab02
Last modified: 02/10/2024
Purpose: A program that defines a main method which obtains input file
from user and transfers program control to Executive class.
'''

from executive import Executive

def main():
  file_name = input("Enter the input file: ")
  my_exec = Executive(file_name)
  my_exec.run()

if __name__ == "__main__":
  main()