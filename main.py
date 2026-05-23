from colorama import init, Fore
import os

# Initialize colorama
init(autoreset=True)

# Clear terminal screen
def clear_console():
    os.system("cls" if os.name == "nt" else "clear")

# Start screen
print(Fore.CYAN + "=" * 48)
print(Fore.CYAN + "                GPA CALCULATOR")
print(Fore.CYAN + "=" * 48)
print(Fore.YELLOW + "Enter data in the format: credit grade")
print(Fore.YELLOW + "Example: 5 4")
print(Fore.RED + "Type 'exit' to quit")

input(Fore.GREEN + "\nPress ENTER to start...")

clear_console()

total_points = 0
total_credits = 0
subject_number = 1

# Main input loop
while True:

    user_input = input(
        Fore.GREEN + f"[{subject_number}] Enter credit and grade: "
    ).strip()

    # Exit program
    if user_input.lower() == "exit":
        break

    data = user_input.split()

    # Validate input length
    if len(data) != 2:
        print(Fore.RED + "Error: you must enter 2 values\n")
        continue

    try:
        credit = float(data[0])
        grade = float(data[1])

        # Invalid grade becomes 0
        if not (2.4 <= grade <= 5):
            grade = 0

        total_points += credit * grade
        total_credits += credit
        subject_number += 1

    # Handle non-numeric input
    except ValueError:
        print(Fore.RED + "Error: enter numbers only\n")

clear_console()

# GPA result
print(Fore.CYAN + "=" * 48)
print(Fore.CYAN + "                     RESULT")
print(Fore.CYAN + "=" * 48)

if total_credits > 0:
    gpa = round(total_points / total_credits, 3)
    print(Fore.GREEN + f"\nYour GPA: {gpa}\n")
else:
    print(Fore.RED + "\n              No data entered\n")

print(Fore.CYAN + "=" * 48)

# Prevent console from closing
input(Fore.YELLOW + "\nPress ENTER to exit...")