import time
current_floor = 10

floor_list = []

button_pressed = int(input("Number of buttons pressed: "))

for i in range(button_pressed):
    floor = int(input("Which floor to go? (0-10): "))

    if 0 <= floor <= 10:
        floor_list.append(floor)
    else:
        print("Invalid Floor!")

# Since lift is at 10th floor, move downward
floor_list.sort(reverse= True)

print("\nRequest List:", floor_list)

for floor in floor_list:
    print(f"\nLift moving from Floor {current_floor} to Floor {floor}")

    while current_floor > floor:
        time.sleep(1)
        current_floor -= 1
        print("Reached Floor", current_floor)

    print("Door Open")
    time.sleep(2)

    print("Door Close")

