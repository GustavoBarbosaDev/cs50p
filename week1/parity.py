def main():
    number = int(input("Enter a number: "))

    if is_even(number):
        print(f"The number {number} is even")
    else:
        print(f"The number {number} is odd")

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
    # Pythonic Expression 
    # return True if n% 2 == 0 else False
    # Ou
    # return n % 2 == 0
 
main()