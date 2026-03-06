from random import randint

tries = 0
secret_number = randint(1, 100)
estimated = 0
name = input("Tell me your name: ")

print(f"Well, {name}, I've thought about a number between 1 and 100 \n You have 8 tries")

while tries < 8:
    estimated = int(input("What is the number? "))
    tries += 1

    if estimated not in range(1, 101):
        print("Your number is not between the range 1 to 100")
    elif estimated < secret_number:
        print("My number is higher")
    elif estimated > secret_number:
        print("My number is lower")
    else:
        print(f"Congrats {name}! You\'ve had guessed in {tries} tries")
        break

if estimated != secret_number:
    print(f"Sorry! You\'ve run out of tries. The secret number was {secret_number}")

