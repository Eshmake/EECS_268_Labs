#executive.py

'''
Author: Sina Asheghalishahi
KUID: 3127403
Date: 02/10/2024
Lab: lab02
Last modified: 02/11/2024
Purpose: A program that defines a class representing execution of the program
requirements as a data type.
'''

from cpu_scheduler import CPU_Scheduler

class Executive:
    def __init__(self, filename):
        self._filename = filename
        self._commList = []

        file = open(self._filename, "r")

        for line in file:
            self._commList.append(line.strip().split(" "))
        
        file.close()


    def run(self):

        cpu1 = CPU_Scheduler()
        
        for command in self._commList:

            if(command[0] == "START"):
                name = command[1]
                cpu1.addProcess(name)

            elif(command[0] == "CALL"):
                name = command[1]
                handle = command[2]

                if (handle.lower() == "no"):
                    canHandle = False
                else:
                    canHandle = True

                if(cpu1.getQueue().is_empty()):
                    print(f"No process found to call {name}")
                else:
                    cpu1.getQueue().peek_front().callFunc(name, canHandle)
                    cpu1.backProcess()


            elif(command[0] == "RETURN"):

                if(cpu1.getQueue().is_empty()):
                    print("No process found to return")
                else:
                    back = cpu1.getQueue().peek_front().retFunc()

                    if(back):
                        cpu1.backProcess()
                    else:
                        cpu1.remProcess()


            elif(command[0] == "RAISE"):
                if(cpu1.getQueue().is_empty()):
                    print("No process found to raise")
                else:
                    back = cpu1.getQueue().peek_front().raiseExc()

                    if(back):
                        cpu1.backProcess()
                    else:
                        cpu1.remProcess()

