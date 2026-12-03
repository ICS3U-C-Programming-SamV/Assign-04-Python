#!/usr/bin/env python3
# Created By: Sam V
# Date: December 2nd, 2026
# This program calculates the sum of even and odd integers entered by the user.

def main():
    # 1. Initialize variables
    even_sum = 0
    odd_sum = 0
    valid_entries = 0
    
    # 2. Get target count
    # (Assuming the user enters a valid number for the initial prompt)
    num_count = int(input("How many integers do you want to enter?: "))
    
    prompt_message = "Enter an integer: "
    
    # 3. Process user input
    while valid_entries < num_count:
        user_input = input(prompt_message)
        
        try:
            # Try to convert the input into an integer
            number = int(user_input)
            
            # If successful, check if it is even or odd
            if number % 2 == 0:
                even_sum = even_sum + number
            else:
                odd_sum = odd_sum + number
                
            # Increase the count of valid entries
            valid_entries = valid_entries + 1
            
            # Reset the prompt message for the next successful loop
            prompt_message = "Enter an integer: "
            
        except ValueError:
            # If the input was not a valid integer, this block runs
            # We change the prompt message for the next iteration to match the error
            prompt_message = f"{user_input} is not an integer. Enter an integer: "

    # 4. Display Output
    print(f"The sum of the even integers is: {even_sum}")
    print(f"The sum of the odd integers is: {odd_sum}")

# Run the program
if __name__ == "__main__":
    main()