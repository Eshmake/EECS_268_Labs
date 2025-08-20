#lab04_exercise01.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/22/2024
Lab: lab04
Last modified: 02/22/2024
Purpose: A program that defines a recursive exponentiation function.
'''

def rec_power(base, power):
    if(power == 0):
        return 1
    else:
        return base * rec_power(base, power-1)
    
def main():
    ultCheck = False
    checkBase = False
    checkPower1 = False
    checkPower2 = False

    while(not ultCheck):
        while(not checkBase):
            try:
                base = int(input("Enter a base: "))
                checkBase = True
            except:
                print("Enter an valid base.")

        while(not checkPower1):
            try:
                power = int(input("Enter a power: "))
                checkPower1 = True
            except:
                print("Enter a valid power.")

        while(not checkPower2 and checkPower1):
            try:
                if(power >= 0):
                        checkPower2 = True
                else:
                    print("Power must be zero or larger.")
                    power = int(input("Enter a power: "))

            except:
                print("Enter a valid power.")
                checkPower1 = False
            
        if(checkBase and checkPower1 and checkPower2):
            ultCheck = True



    print(f"Answer: {rec_power(base, power)}")


main()


        
