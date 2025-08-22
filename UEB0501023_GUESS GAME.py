import random
print("you have 10 chances to guess the number between 1 and 100")
#generate the random number*once*outside the loop
number=random.randint(1,100)
for i in range(10):
        try:
                user_guess=int(input(f"chance{i+1}:enter your guess:"))
        except ValueError:print("invalid input.please enter an integer.")
        continue # skip the rest of this iteration and prompt again

                

        if user_guess < number:print("too low.try again.")
        elif user_guess >number:print("too high.try again.")
        else:
                print(f"congratulations!you guessed the number{number} in{i+1}tries.")
                break #exist the loop because the user guessed correctly 
else:# this "else" belongs to the "for" loop;it execute if the loop finishes without a"break"
        print(f"you ran out of chances.the number was{number}.")
        