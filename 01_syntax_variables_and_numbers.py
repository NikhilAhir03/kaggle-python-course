# Kaggle Learn - Python
# Exercise 1: Syntax, Variables, and Numbers

# Question 0: favourite colour
color = 'blue'

# Question 1: area of a circle
pi = 3.14159  # approximate
diameter = 3
radius = diameter / 2
area = pi * radius ** 2
print(area)

# Question 2: swap a and b
a = [1, 2, 3]
b = [3, 2, 1]
a, b = b, a
print(a, b)

# Question 3a: add parentheses so it evaluates to 1
print((5 - 3) // 2)

# Question 3b: add parentheses so it evaluates to 0
print(8 - 3 * 2 - (1 + 1))

# Question 4: candies left over after splitting evenly between 3 friends
alice_candies = 121
bob_candies = 77
carol_candies = 109
to_smash = (alice_candies + bob_candies + carol_candies) % 3
print(to_smash)
