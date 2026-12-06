numbers = []

for i in range(5):
    number = float(input(f"Enter number {i+1} : "))
    numbers.append(number)

average = sum(numbers) / len(numbers)
print("The average is: ", average)

    