print("Welcome to the Pattern Generator and Number Analyzer!\n")

print("Select an option:")
print("1. Right-angled Triangle")
print("2. Pyramid")
print("3. Left-angled Triangle")
print("4. Analyze a Range of Numbers")

choice = int(input("Enter your choice: "))

if choice == 1:
    rows = int(input("Enter the number of rows for the pattern: "))

    print("Pattern:")
    for i in range(1, rows + 1):
        print("*" * i)

elif choice == 2:
    rows = int(input("Enter the number of rows for the pattern: "))

    print("Pattern:")
    for i in range(1, rows + 1):
        print("*" * (2 * i - 1))

elif choice == 3:
    rows = int(input("Enter the number of rows for the pattern: "))

    print("Pattern:")
    for i in range(1, rows + 1):
        print( "*" * i)

elif choice == 4:
    start = int(input("Enter the start of the range: "))
    end = int(input("Enter the end of the range: "))

    total = 0

    for i in range(start, end + 1):
        if i % 2 == 0:
            print(f"Number {i} is Even")
        else:
            print(f"Number {i} is Odd")
         
      

    

else:
    print("Ye Number invalid hai ")
