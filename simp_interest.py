#!/usr/bin/env python3
# created by : Adrian student
# Date : 27th Nov 2026
# This program asks the user for the  principal,
# rate, and time period of a particular operation ,
# calculates the simple interest of that operation
# and then displays the result to the user.


def calc_simp(principal, time, rate):
    # calculate simple interest
    simp_interest = float(principal * time * rate) / 100
    return simp_interest


# create a function to get inputs
def main():
    # display welcoming statement
    print("Welcome to the simple interest calculator.")

    # Get principal as str
    principal_as_str = input("Enter the principal (CAD$): ")

    # Cast the principal from string to integer
    try:
        principal_as_float = float(principal_as_str)
        # Get the time as a string
        time_as_str = input("Enter the time (years): ")

        # Cast the time from string to integer
        try:
            time_as_float = float(time_as_str)
            # Get the rate as a string
            rate_as_str = input("Enter the rate (%): ")

            # Cast the rate from string to integer
            try:
                rate_as_float = float(rate_as_str)
                # Check if all user inputs are positive numbers
                if principal_as_float != 0 or time_as_float != 0 or rate_as_float != 0:
                    # check if the user inputs are positive numbers
                    if (
                        principal_as_float > 0
                        and time_as_float > 0
                        and rate_as_float > 0
                    ):
                        # Call the function calc_simp()
                        simp_intr = calc_simp(
                            principal_as_float, time_as_float, rate_as_float
                        )
                        # Display the simple interest to the user
                        print("The simple interest is : ${}CAD".format(simp_intr))
                    else:
                        print("sorry all values have to be greater than 0.")
                else:
                    print("sorry 0 is not acceptable as a valid number.")
            except ValueError:
                print(f"sorry {rate_as_str} is not a number.")
        except ValueError:
            print(f"sorry {time_as_str} is not a number.")
    except ValueError:
        print(f"sorry {principal_as_str} is not a number.")
    finally:
        print("Thanks for using this program.")


if __name__ == "__main__":
    main()
