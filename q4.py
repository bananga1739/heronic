# q4.py
motor_running = False

while True:
    print("\nFollowing services are available:")
    print("1. Start the motor")
    print("2. Stop the motor")
    print("3. Display help")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice(1..4): "))
    except ValueError:
        print("Wrong choice, please re-enter your choice")
        continue

    if choice == 1:
        if motor_running:
            print("Motor is already started.")
        else:
            motor_running = True
            print("Motor started")

    elif choice == 2:
        if not motor_running:
            print("The motor is not yet started.")
        else:
            motor_running = False
            print("Motor stopped")

    elif choice == 3:
        print("Press 1 to start the motor")
        print("Press 2 to stop the motor")
        print("Press 4 to exit the program")

    elif choice == 4:
        print("Program Terminated")
        break

    else:
        print("Wrong choice, please re-enter your choice")