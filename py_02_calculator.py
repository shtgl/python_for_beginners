def arithmetic_calculator(a:int, b:int, c:int):
    if c == 1:
        return a+b
    elif c == 2:
        return a-b if a>b else b-a
    elif c == 3:
        return a*b
    else:
        return a/b if b!=0 else print("Cannot divide with 0")

if __name__ == "__main__":
    print("What do you want to perform (Choose a number from below list)")
    c = int(input("1. Addition\n2. Subtraction\n3. Multiplication\n4.Division\n"))
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    result = arithmetic_calculator(a, b, c)
    print(f"The answer is {result}")

  