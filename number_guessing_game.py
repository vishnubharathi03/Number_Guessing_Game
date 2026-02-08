import random 

print("🎯 Welcome to  Number Guessing Game.........\n")
print("I have selected a number between 1 and 1000.\n")
print("Type 'exit'  to quit the game.\n")

secret_number = random.randint(1,1000)
attempts = 0

while True:
    user_input=input("Enter your guess: ")

    if user_input.lower()=='exit':
        print("Game exited. The number was:", secret_number)
        break

    try:
        guess = int(user_input)
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    attempts +=1

    if guess<secret_number:
        print(" Too Low! Try again.\n")

    elif guess>secret_number:
        print(" Too High! Try again.\n")

    else:

        print(f"Congratulations! You guessed the number in {attempts} attempts.")

        break            