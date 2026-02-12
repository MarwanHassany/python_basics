import random
tries = 1
while tries:
    x = 0
    numbers =[]
    while x <=10:
        numbers += [x]
        x += 1
    computer_num = random.choice(numbers)
    player_num = int(input("Guess the number that the computer chose between 0 and 10\n"))
    
    again = 1
    while again:
        if computer_num == player_num:
            print("You guessed it, How?\n")
            break
        elif player_num > computer_num:
            print ("Too high")
            player_num=int(input("Try another one\n"))
        elif player_num < computer_num:
            print ("Too low")
            player_num=int(input("Try another one\n"))
    choice = input("Want to play again? yes or no\n")
    if choice == "No" or choice == "no":
        tries = 0
        print("goodbye!")
