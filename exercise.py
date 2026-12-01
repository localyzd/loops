# Write a program that handles the "FizzBuzz" problem.
# The program will print every number from 1 to 100, with some exceptions:
# If the number is divisible by 3, print "Fizz" instead of the number.
# If the number is divisible by 5, print "Buzz" instead of the number.
# If the number is divisible by both 3 AND 5, print "FizzBuzz".
# Write all this as a function

# The output should look like this:

'''
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
16
etc...
'''

def fizzBuzz():
    for i in range(1, 100):
        if i % 3 == 0:
            fizz = "Fizz"
        else:
            fizz = ""
        if i % 5 == 0:
            buzz = "Buzz"
        else:
            buzz = ""
        if fizz or buzz:
            print(f"{fizz}{buzz}")
        else:
            print(i)
fizzBuzz()