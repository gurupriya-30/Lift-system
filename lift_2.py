# ==============================
# Smart Lift System
# ==============================

current_floor = 0

up_requests = []
down_requests = []

while True:
    print("==========LIFT=============")
    print("\n==========================")
    print("Current Floor :", current_floor)
    print("UP Requests   :", up_requests)
    print("DOWN Requests :", down_requests)
    print("==========================")

    print("\n1. Press Floor Button")
    print("2. Move Lift")
    print("3. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":

        floor = int(input("Enter Floor (0-10): "))

        if floor < 0 or floor > 10:
            print("Invalid Floor!")

        elif floor == current_floor:
            print("Lift is already here.")

        elif floor > current_floor:
            if floor not in up_requests:
                up_requests.append(floor)
                up_requests.sort()
                print("UP Request Added.")

        else:
            if floor not in down_requests:
                down_requests.append(floor)
                down_requests.sort(reverse=True)
                print("DOWN Request Added.")

    elif choice == "2":

        # Move Up First
        while up_requests:

            target = up_requests.pop(0)

            while current_floor < target:
                current_floor += 1
                print("Moving Up -> Floor", current_floor)

            print("Door Open at Floor", current_floor)

        # Then Move Down
        while down_requests:

            target = down_requests.pop(0)

            while current_floor > target:
                current_floor -= 1
                print("Moving Down -> Floor", current_floor)

            print("Door Open at Floor", current_floor)

        if not up_requests and not down_requests:
            print("No Pending Requests.")

    elif choice == "3":
        print("Lift System Closed.")
        break

    else:
        print("Invalid Choice!")