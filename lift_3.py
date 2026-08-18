import time
floor_list=[]
current_floor =0
button_pressed=int(input("Number of button pressed"))
for i in range (button_pressed):
    floor = int(input("Which floor to go!"))
    floor_list.append(floor)
    floor_list.sort()

print("Request_list",floor_list)

for i in floor_list:
    time.sleep(2)
    print("door open")
    print("your way for floor",i)