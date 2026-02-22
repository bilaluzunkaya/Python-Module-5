""""
Ans1

import random

num_dice = int(input("How many dice to roll: "))
total_sum = 0

for _ in range(num_dice):
    roll = random.randint(1, 6)
    total_sum += roll

print(f"Sum of the dice: {total_sum}")

Ans2
numbers = []

while True:
    user_input = input("Enter a number: ")
    if user_input == "":
        break
    numbers.append(float(user_input))

# Listeyi büyükten küçüğe sırala
numbers.sort(reverse=True)

print("The greatest numbers in descending order:")

# Listenin ilk 5 elemanını (veya liste daha kısaysa hepsini) yazdır
for n in numbers[:5]:
    print(n)

Ans3
number = int(input("Enter an integer: "))

if number <= 1:
    is_prime = False
else:
    is_prime = True
    for i in range(2, int(number**0.5) + 1):
        if number % i == 0:
            is_prime = False
            break

if is_prime:
    print(f"{number} is a prime number.")
else:
    print(f"{number} is not a prime number.")

Ans4
cities = []

for i in range(5):
    city = input("Enter the name of a city: ")
    cities.append(city)

print()
print()
print("The cities you entered:")
for city in cities:
    print(city)
"""
