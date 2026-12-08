# Kaggle Learn - Python
# Exercise 5: Loops and List Comprehensions
import random


# Question 1: fix the bug
# The original loop returned False as soon as it saw the first number that
# wasn't divisible by 7, so it only ever checked the first number.
def has_lucky_number(nums):
    """Return whether the given list of numbers is lucky. A lucky list contains
    at least one number divisible by 7.
    """
    return any([num % 7 == 0 for num in nums])


print(has_lucky_number([1, 2, 14]), has_lucky_number([1, 2, 3]))


# Question 2: [1, 2, 3, 4] > 2 raises a TypeError in Python,
# so compare each element separately instead.
def elementwise_greater_than(L, thresh):
    """Return a list with the same length as L, where the value at index i is
    True if L[i] is greater than thresh, and False otherwise.

    >>> elementwise_greater_than([1, 2, 3, 4], 2)
    [False, False, True, True]
    """
    return [ele > thresh for ele in L]


print(elementwise_greater_than([1, 2, 3, 4], 2))


# Question 3: has the same meal been served two days in a row?
def menu_is_boring(meals):
    """Given a list of meals served over some period of time, return True if the
    same meal has ever been served two days in a row, and False otherwise.
    """
    return any([meals[i] == meals[i + 1] for i in range(len(meals) - 1)])


print(menu_is_boring(['Spam', 'Eggs', 'Eggs']), menu_is_boring(['Spam', 'Eggs', 'Spam']))


# Question 4: estimate the average net payout of a slot machine (Monte Carlo)
# play_slot_machine() is provided by Kaggle's exercise and already returns the
# net result of one play (the $1 cost is included, so a losing pull returns -1).
# This stand-in just lets the file run on its own.
def play_slot_machine():
    return random.choice([-1] * 9 + [9])


def estimate_average_slot_payout(n_runs):
    """Run the slot machine n_runs times and return the average net profit per run.
    """
    return sum([play_slot_machine() for i in range(n_runs)]) / n_runs


# Kaggle's answer: the exact expected value of one pull is about 0.025 (2.5 cents).
print(estimate_average_slot_payout(100000))
