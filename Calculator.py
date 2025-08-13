def calc():
    OperationsList = [
        "[+] Addition. ",
        "[-] Subtraction. ",
        "[*] Multiplication. ",
        "[/] Division. ",
    ]

    for i in OperationsList:
        print(i)

    result = 0
    numOne = int(input("Enter The Number: "))

    while True:
        operation = input("Enter The Operation: ")
        if operation == "=":
            break

        NumTwo = int(input("Enter The Number: "))
        if operation == "+":
            result = numOne + NumTwo
        elif operation == "-":
            result = numOne - NumTwo
        elif operation == "*":
            result = numOne * NumTwo
        elif operation == "/":
            if NumTwo == 0:
                print("Error: Division by zero is not allowed [ + | - | * | / ]")
                continue
            else:
                result = numOne / NumTwo
        else:
            print("Invalid operation. Please try again.")
            continue

    print("Result: ", result)
                    
def pow():
    
    num = int(input("Enter a number: "))
    power = int(input("Enter the power: "))    
    result = num ** power
    return result

def units():
    
    pick = input("Choose a unit conversion: \n(1). Large Units\n(2). Small Units\n")
    largeUnits =[
        "[1] M  To  CK",
        "[2] M  To mm",
        "[3] Km To m",
        "[4] ft To in",
        "[5] in To cm",
    ]
    smallUnits = [
        "[1] CM to M",
        "[2] mm to M",
        "[3] m  to Km",
        "[4] m  to ft",
        "[5] cm to in",
    ]
    
    if pick == "1":
        
        for i in largeUnits:
            print(i)
        choice = input("Enter your choice: ")
        
        value = float(input("Enter the value to convert: "))
        
        if choice == "1":
            result = value / 100
        elif choice == "2":
            result = value / 1000
        elif choice == "3":
            result = value / 1000
        elif choice == "4":
            result = value / 0.3048
        elif choice == "5":
            result = value / 2.54
        else:
            print("Invalid choice. Please try again.")
            return
            
    elif pick == "2":
        
        
        for i in smallUnits:
            print(i)
        
        choice = input("Enter your choice: ")
        
        value = float(input("Enter the value to convert: "))
        
        if choice == "1":
            result = value * 100
        elif choice == "2":
            result = value * 1000
        elif choice == "3":
            result = value / 1000
        elif choice == "4":
            result = value * 3.28084
        elif choice == "5":
            result = value * 2.54
       
            
    print("Result converted: ", result)


def main():
    print("*"*40)
    print("Welcome to the Calculator Program")
    print("*"*40,"\n")
   
    listOperations =[
        "[1] Calculator",
        "[2] Power Function",
        "[3] Unit Conversion"
    ]
    for i in listOperations:
        print(i)
    print("\n")
    pick = input("Choose a Operations: ")
    if pick == "1":
        calc()
    elif pick == "2":
        print("Result:", pow())
    elif pick == "3":
        units()
    else:
        print("Invalid choice. Please try again.")

main()