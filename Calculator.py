from replit import clear
logo = """
 _____________________
|  _________________  |
| | Pythonista   0. | |  .----------------.  .----------------.  .----------------.  .----------------. 
| |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
|  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
| | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
| |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
| | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
| |___|___|___| |___| | | |  \ `.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ `.___.'\  | |
| | 1 | 2 | 3 | | x | | | |   `._____.'  | || ||____|  |____|| || |  |________|  | || |   `._____.'  | |
| |___|___|___| |___| | | |              | || |              | || |              | || |              | |
| | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
| |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------' 
|_____________________|
"""
def calculator():
    clear()
    print(logo)

    def add(n1, n2):
        return n1+n2

    def subtract(n1, n2):
        return n1-n2

    def multiply(n1, n2):
        return n1*n2

    def divide(n1, n2):
        return n1/n2

    operators={
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    num1 = float(input("What's the first number? :"))
    should_continue = True
    while should_continue:
        for key in operators:
            print(key)
        c = input("Enter the operator : ")
        num2 = float(input("What's the second number? :"))
        cal = operators[c]
        answer = cal(num1, num2)
        print(f"{num1} {c} {num2} = {answer}")

        if input(f"Enter 'y' to continue calculation with {answer}, or type 'n' to start a new calculation. :")=='y':
            num1 = answer
        else:
            should_continue=False
            calculator()

calculator()
