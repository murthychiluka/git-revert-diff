def greet(name):
    return f"Hello, {name}! Welcome to Python."

def find_even_numbers(limit):
    even_numbers = []
    for i in range(1, limit + 1):
        if i % 2 == 0:
            even_numbers.append(i)
    return even_numbers

def main():
    print("=== Python Sample Program ===")

    name = input("Enter your name: ")
    print(greet(name))

    number = int(input("Enter a number: "))
    evens = find_even_numbers(number)

    print(f"\nEven numbers from 1 to {number}:")
    print(evens)
    test

if __name__ == "__main__":
    main()