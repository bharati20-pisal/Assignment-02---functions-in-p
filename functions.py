#1.Even or Odd Function
#Write a function is_even(n) that returns "Even" if the number is even, otherwise "Odd".

def is_even(n):
    if n % 2 == 0:
       return "Even"
    else:
        return "Odd"
    
num=int(input("Enter a number:"))
print(is_even(num))

'''2.Largest of Two Numbers
Write a function largest(a, b) that returns the larger number.'''

def largest(a, b):
    if a > b:
        return a
    else:
        return b


num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
print("Largest number is:", largest(num1,num2))

'''3.Print Numbers
Write a function print_numbers(n) that prints numbers from 1 to n using a loop.'''
def print_numbers(n):
    for i in range(1, n + 1):
        print(i)

n = int(input("Enter a number: "))
print_numbers(n)

'''4.Sum of Numbers
Write a function sum_n(n) that returns the sum of numbers from 1 to n.'''
def sum_n(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i
    return total

n = int(input("Enter a number: "))
result = sum_n(n)
print("Sum of numbers:", result)

'''5.Multiplication Table
Write a function table(n) that prints the multiplication table of n from 1 to 10.'''

def table(n):
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)

n = int(input("Enter a number: "))
table(n)

'''6.Count Even Numbers
Write a function that takes a list and returns how many even numbers it contains.
Example:
count_even([1, 2, 3, 4, 6])
Output:3'''

def count_even(numbers):
    count = 0

    for i in numbers:
        if i % 2 == 0:
            count = count + 1

    return count

result = count_even([1, 2, 3, 4, 6])
print("Count of even numbers:", result)

'''7.Find Maximum
Without using max(), write a function that returns the largest number in a list.'''

def find_max(numbers):
    largest = numbers[0]

    for i in numbers:
        if i > largest:
            largest = i

    return largest

result = find_max([10, 25, 5, 40, 15])
print("Largest number:", result)


'''11.FizzBuzz
Write a function that prints numbers from 1 to 100.
If divisible by 3, print "Fizz".
If divisible by 5, print "Buzz".
If divisible by both, print "FizzBuzz".'''


def fizzbuzz():
    for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

fizzbuzz()


'''12.Palindrome Checker
Write a function that returns True if a string is a palindrome.'''

def is_palindrome(string):
    if string == string[::-1]:
        return True
    else:
        return False


print(is_palindrome("madam"))
print(is_palindrome("hello"))


'''13.Count Vowels
Write a function that counts the vowels in a string.'''


def count_vowels(string):
    count = 0

    for char in string:
        if char.lower() in "aeiou":
            count += 1

    return count

print(count_vowels("Hello World"))
print(count_vowels("Python Programming"))

'''14.Second Largest Number
Write a function that returns the second largest number in a list without using sort().'''


def second_largest(numbers):
    largest = float('-inf')
    second = float('-inf')

    for num in numbers:
        if num > largest:
            second = largest
            largest = num
        elif num > second and num != largest:
            second = num

    if second == float('-inf'):
        return "No second largest number"

    return second

numbers = [10, 20, 5, 40, 30]

print("Second largest number:", second_largest(numbers))

'''15.Guessing Game
Generate a random number between 1 and 10.
Keep asking the user to guess until they get it right.
Use a loop, conditionals, and functions.'''


import random

def guessing_game():
    number = random.randint(1, 10)

    while True:
        guess = int(input("Guess a number between 1 and 10: "))

        if guess == number:
            print("Congratulations! You guessed the correct number.")
            break
        elif guess < number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")


guessing_game()

'''  Write a function grade(marks) that:
Returns "A" for marks ≥ 90
Returns "B" for marks ≥ 80
Returns "C" for marks ≥ 70
Returns "D" for marks ≥ 60
Otherwise returns "F"'''


def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

print(grade(95))
print(grade(85))
print(grade(75))
print(grade(65))
print(grade(50))



