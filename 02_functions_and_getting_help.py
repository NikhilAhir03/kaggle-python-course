# Kaggle Learn - Python
# Exercise 2: Functions and Getting Help


# Question 1: round a number to two decimal places
def round_to_two_places(num):
    """Return the given number rounded to two decimal places.

    >>> round_to_two_places(3.14159)
    3.14
    """
    return round(num, 2)


print(round_to_two_places(3.14159))

# Question 2: a negative ndigits rounds to the left of the decimal point
# (tens, hundreds, ...), which is handy for rough figures like 1,200.
print(round(1234.5678, -2), round(1234.5678, -1))


# Question 3: candies to smash, with an optional number of friends
def to_smash(total_candies, n_friends=3):
    """Return the number of leftover candies that must be smashed after distributing
    the given number of candies evenly between n_friends friends (3 by default).

    >>> to_smash(91)
    1
    """
    return total_candies % n_friends


print(to_smash(91), to_smash(91, 4))

# Question 4: fixed versions of the buggy code
# a) The function name was misspelled ("ruound").
print(round_to_two_places(9.9999))

# b) abs() takes one argument, so apply it to each variable separately.
x = -10
y = 5
# Which of the two variables above has the smallest absolute value?
smallest_abs = min(abs(x), abs(y))
print(smallest_abs)


# c) The return statement must be indented inside the function body.
def f(x):
    y = abs(x)
    return y


print(f(5))
