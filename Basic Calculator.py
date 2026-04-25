Calculator = {}

def Add():
    try:
        first = int(input("Enter the first number: "))
        second = int(input("Enter the second number: "))
        sum_result = first + second
    except ValueError:
        print("Invalid input! Please enter a valid number.")
    else:
        print(f"Result: {sum_result}")


def Subtract():
    try:
        first = int(input("Enter the first number: "))
        second = int(input("Enter the second number: "))
        sum_result = first - second
    except ValueError:
        print("Invalid input! Please enter a valid number.")
    else:
        print(f"Result: {sum_result}")
 
 
def Multiply():
    try:
        first = int(input("Enter the first number: "))
        second = int(input("Enter the second number: "))
        sum_result = first * second

    except ValueError:
        print("Invalid input! Please enter a valid number.")
    else:
        print(f"Result: {sum_result}")
 
def Divide():
    try:
        first = int(input("Enter the first number: "))
        second = int(input("Enter the second number: "))
        sum_result = first / second
    except ZeroDivisionError:
        print("You cannot divide by zero! Please try again")
    except ValueError:
        print("Invalid input! Please enter a valid number.")
    else:
        print(f"Result: {sum_result}")
    

def main():
    while True:
        print("\nCalculator Menu:")  
        print("1. Add")  
        print("2. Subtract")  
        print("3. Multiply")  
        print("4. Divide") 
        print("5. Exit")  
        
        choice = input("Enter your choice (1-5): ")  
        
        if choice == '1':
            Add() 
        elif choice == '2':
            Subtract()
        elif choice == '3':
            Multiply()
        elif choice == '4':
            Divide()
        elif choice == '5':
            print("You are exiting the calculator. Goodbye, Come again!") 
            break 
        else:
            print("Invalid choice. Please choose a valid option (1-5).")
 
 

if __name__ == "__main__":
    main()
 