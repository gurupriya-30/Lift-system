import time
n=int(input("number of time lift is pressed"))
def floor1():
    print("Floor 1 reached")
    time.sleep(2)

def floor2():
    print("Floor 2 reached")
    time.sleep(2)

def floor3():
    print("Floor 3 reached")
    time.sleep(2)

def main():
    while True:
        option = int(input("enter the option : "))
        if(option == 1):
            floor1()
        elif(option == 2):
            floor2()
        elif(option == 3):
            floor3()
main()

