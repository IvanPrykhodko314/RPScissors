import random

def game():
    choices = [1, 2, 3]
    try:
        with open("name.txt", "r") as f:
            data = f.readline().strip().split(",")
            saved_name = data[0]
            wins = int(data[1])
            losses = int(data[2])

    except (FileNotFoundError, IndexError, ValueError):
        saved_name = ""
        wins = 0
        losses = 0

    if not saved_name: 
        name = input("New player! Write your name: ")
        with open("name.txt", "w") as f:
            f.write(f"{name},{wins},{losses}")
    else:
        while True:
            loginName = input("Log in with your name: ")
            if loginName == saved_name:
                name = saved_name
                print(f"Welcome back! Record: {wins}W - {losses}L")
                break
            else:
                print("Login failed! Try again.")

    while True:
        choice = input("Main menu:\n 1. Start game \n 2. Check records \n 3. Exit\nYour choice: ")

        if choice == "1":
            humanshot = int(input("Great! Let`s start \n Shoot your shot! \n 1. Rock \n 2. Paper \n 3. Scissors \n Your choice: "))
            computershot = random.choice(choices)

            print(f"Computer chose {computershot}")

            if humanshot == computershot:
                print("It`s a tie!")
            elif (humanshot == 1 and computershot == 3) or (humanshot == 2 and computershot == 1) or (humanshot == 3 and computershot == 2):
                print("You win!")
                wins += 1
            else:
                print("You lose!")
                losses += 1

            with open("name.txt", "w") as f:
                f.write(f"{name},{wins},{losses}")
        elif choice == "2":
            print(f"Record: {wins}W - {losses}L")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

game()