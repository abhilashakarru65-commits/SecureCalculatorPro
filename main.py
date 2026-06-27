from calculator import Calculator
from exceptions import InvalidChoiceError
import logging
import logger

calc = Calculator()

# Statistics
total_calculations = 0
total_errors = 0

addition_count = 0
subtraction_count = 0
multiplication_count = 0
division_count = 0

while True:

    print("\n========== Secure Calculator ==========")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. View History")
    print("6. View Error Log")
    print("7. Statistics")
    print("8. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "8":
        print("Thank you for using Secure Calculator!")

    elif choice == "7":
        print("\n========== Statistics ==========")
        print("Total Calculations :", total_calculations)
        print("Total Errors       :", total_errors)
        print("Addition           :", addition_count)
        print("Subtraction        :", subtraction_count)
        print("Multiplication     :", multiplication_count)
        print("Division           :", division_count)
        print("================================")


    elif choice == "6":
        try:
            with open("error.log", "r") as file:
                data = file.read()
                if data == "":
                    print("No errors found.")
                else:
                    print("\n========== Error Log ==========")
                    print(data)
        except FileNotFoundError:
            print("Error log file not found.")

    elif choice == "5":

        try:
            with open("history.txt", "r") as file:

                data = file.read()

                if data == "":
                    print("No calculations found.")

                else:
                    print("\n===== Calculation History =====")
                    print(data)

        except FileNotFoundError:
            print("History file not found.")

    elif choice in ["1", "2", "3", "4"]:

        try:

            num1 = float(input("Enter First Number: "))
            num2 = float(input("Enter Second Number: "))

            if choice == "1":
                if choice == "1":
                     answer = calc.add(num1, num2)
                     operator = "+"
                     addition_count += 1

            elif choice == "2":
                answer = calc.subtract(num1, num2)
                operator = "-"
                subtraction_count += 1

            elif choice == "3":
                 answer = calc.multiply(num1, num2)
                 operator = "*"
                 multiplication_count += 1

            elif choice == "4":
                answer = calc.divide(num1, num2)
                operator = "/"
                division_count += 1

        except ValueError:
            total_errors += 1
            logging.error("Invalid Input! Please enter numbers only.")
            print("Invalid Input! Please enter numbers only.")

        except ZeroDivisionError:
            total_errors += 1
            logging.error("Cannot divide by zero.")
            print("Cannot divide by zero.")

        else:

            total_calculations += 1

            print("Answer =", answer)

            with open("history.txt", "a") as file:
                file.write(f"{num1} {operator} {num2} = {answer}\n")

        finally:
            print("Calculation Completed.")

    else:
        try:
            total_errors += 1
            raise InvalidChoiceError("Invalid Menu Choice! Please enter a number between 1 and 6.")
        except InvalidChoiceError as e:
            logging.error(e)
print(e)