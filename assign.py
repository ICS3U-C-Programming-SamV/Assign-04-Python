#!/usr/bin/env python3
# Created By: Sam V
# Date: December 2nd, 2026
# This program calculates the sum of even and odd integers entered by the user.

def main():
    even_sum = odd_sum = count = 0
    target = int(input("How many integers do you want to enter? "))
    msg = "Enter an integer: "

    while count < target:
        val = input(msg)
        try:
            num = int(val)
            if num % 2 == 0: even_sum += num
            else: odd_sum += num
            count += 1
            msg = "Enter an integer: "
        except ValueError:
            msg = f"{val} is not an integer. Enter an integer: "

    print(f"The sum of the even integers is: {even_sum}\nThe sum of the odd integers is: {odd_sum}")

if __name__ == "__main__":
    main()