#lab04_exercise02.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/22/2024
Lab: lab04
Last modified: 02/22/2024
Purpose: A program that defines a recursive function imitating
a virus outbreak sequence.
'''


def rec_outbreak(day):
    if(day == 1):
        return 6
    elif(day == 2):
        return 20
    elif(day == 3):
        return 75
    else:
        return rec_outbreak(day-1) + rec_outbreak(day-2) + rec_outbreak(day-3)
    
def main():
    
    ultCheck = False
    check1 = False
    check2 = False

    while(not ultCheck):     
        while(not check1):
            try:
                day = int(input("What day do you want a sick count for?: "))
                check1 = True
            except:
                print("Invalid day")

        while(not check2 and check1):
            try:
                if(day >= 1):
                    check2 = True
                else:
                    print("Invalid day")
                    day = int(input("What day do you want a sick count for?: "))
            except:
                print("Invalid day")
                check1 = False

        if(check1 and check2):
            ultCheck = True

    print(f"Total people with flu: {rec_outbreak(day)}")


main()