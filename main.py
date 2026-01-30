#1 Write a function that accepts any numbers and returns the average.
def num(*args):
    avg = 0
    for n in args:
        avg += n
    total = avg/len(args)
    return total
print(num(2,3,4,5,6))

#2 Write a function that returns the largest of three numbers without using max.
def largest(*args):
    highest = args[0]
    for n in args:
        if n > highest:
            highest = n
    return highest
print(largest(2,56,78,45))

#3 Write a function that counts how many arguments were passed using *args.
def maximum(*args):
    count = 0
    for n in args:
        count += 1
    return count
print(maximum(2,3,4,5,6,6,6,45))

#4 Write a function that prints key and value from **kwargs.
def all(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")
all(name="Abdullah", Skill="Data Scientist")

#5 Lambda to check if a string is palindrome.
full = lambda x : x[::-1].lower() == x.lower()
print(full("Racecar"))

#6 Lambda to return True if a number is divisible by both 3 and 5.
half = lambda x : (x % 5 == 0) and (x % 3 == 0)
(half(15)) 

#7 Lambda to convert Celsius to Fahrenheit.
fahrenheit = lambda x : (x * 1.8)+ 32
print(fahrenheit(23))

#8 Lambda that returns the last element of a list.
last_digit = lambda x : x[-1]
print(last_digit([1,2,3,4,34,45,1]))

#9 From a list of numbers, return only negative numbers.
lst = [1,2,-4,3,-6,5,-8,7]
print(list(filter(lambda x : x < 0,lst)))

#10 Square only odd numbers using map and filter.
lst = [1,2,-4,3,-6,5,-8,7]
print(list(map(lambda x : x**2, filter(lambda x: x % 2 != 0,lst ))))

#11 From a list of strings, return strings that start with a vowel.
lst2 = ['Abdullah','hamza','ali','hello','obvious']
vowels = 'aeiou'
print(list(filter(lambda x : (x[0].lower() in vowels),lst2)))

#12 Convert a list of strings to their lengths.
hello = ["apple", "banana", "cherry", "date"]
print(list(map(lambda x : len(x),hello)))

#13 Given a list of salaries, add 10 percent bonus only to salaries above 50k.
salaries = [20000,30000,40000,10000,100000,10000000,3450000]
Increment = list(map(lambda x : x * 1.10 if x > 50000 else x,salaries))
print(Increment)

#14 From a list of emails, filter only gmail addresses.
emails = [
    "john@gmail.com",
    "jane@yahoo.com",
    "bob@hotmail.com",
    "alice@gmail.com",
    "charlie@outlook.com",
    "dave@gmail.com",
    "eve@icloud.com",
    "frank@gmail.co.uk",
    "grace@company.com",
    "harry@student.edu",
    "isabella@gmail.com",
    "jack@protonmail.com"
]
gmail = '@gmail.com'
filtering = list(filter(lambda x : gmail in x,emails))
print(filtering)

# From a list of marks, return only passing marks and then add 5 grace marks.
marks = [
    35,    # Fail
    42,    # Fail
    50,    # Pass (exact passing)
    55,    # Pass
    60,    # Pass
    65,    # Pass
    33,    # Fail
    70,    # Pass
    75,    # Pass
    80,    # Pass
    85,    # Pass
    90,    # Pass
    25,    # Fail
    48,    # Fail
    52,    # Pass
    58,    # Pass
    62,    # Pass
    68,    # Pass
    72,    # Pass
    78,    # Pass
    82,    # Pass
    88,    # Pass
    92,    # Pass
    95,    # Pass
    30,    # Fail
    45,    # Fail
]
passed = list(map(lambda x : x + 5, filter(lambda x : x >= 50,marks)))
print(passed)