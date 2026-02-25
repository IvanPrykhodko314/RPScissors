import random

def game(self):
    choices = [1, 2, 3]
    try:
        with open("name.txt", "r") as f:
            data = f.readline().strip().split(",")
            saved_name = data[0]
            self.wins = int(data[1])
            self.losses = int(data[2])
    
    except (FileNotFoundError, IndexError, ValueError):
        saved_name = ""
        self.wins = 0
        self.losses = 0

    if not saved_name: 
        self.name = input("New player! Write your name: ")
        with open("name.txt", "w") as f:
            f.write(f"{self.name},{self.wins},{self.losses}")

    else:
        while True:
            loginName = input(f"Log in with your name: ")
            if loginName == saved_name:
                self.name = saved_name
                print(f"Welcome back! Record: {self.wins}W - {self.losses}L")
                break
            else:
                print("Login failed! Try again.")

    while True:
        choice = input("Main menu:\n 1. Start game \n 2. Check records \n 3. Exit\nYour choice: ")

        if choice == "1":
            self.humanshot = int(input("Great! Let`s start \n Shoot your shot! \n 1. Rock \n 2. Paper \n 3. Scissors \n Your choice: "))
            self.computershot = random.choice(choices)

            print(f"Computer chose {self.computershot}")

            if self.humanshot == self.computershot:
                print("It`s a tie!")
            elif (self.humanshot == 1 and self.computershot == 3) or \
                 (self.humanshot == 2 and self.computershot == 1) or \
                 (self.humanshot == 3 and self.computershot == 2):
                print("You win!")
                self.wins += 1
            else:
                print("You lose!")
                self.losses += 1

            with open("name.txt", "w") as f:
                f.write(f"{self.name},{self.wins},{self.losses}")

        elif choice == "2":
            print(f"Record: {self.wins}W - {self.losses}L")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")